"""A bounded, persistent text workspace with offline Python execution for Hermes."""

import argparse
import contextlib
import ctypes
import errno
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile

if __package__:
    from .github_public_search import PROTOCOL_VERSIONS, serve, tool_result
else:
    from github_public_search import PROTOCOL_VERSIONS, serve, tool_result


MAX_FILE_BYTES = 64 * 1024
MAX_WORKSPACE_BYTES = 4 * 1024 * 1024
MAX_ENTRIES = 96
MAX_OUTPUT_BYTES = 8192
PATH_COMPONENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}\Z")
PATH_SCHEMA = {"type": "string", "maxLength": 256,
               "description": "Relative path in the coding workspace, e.g. project/main.py"}


def tool(name, description, properties, required, read_only):
    return {"name": name, "description": description,
            "inputSchema": {"type": "object", "properties": properties,
                            "required": required, "additionalProperties": False},
            "annotations": {"readOnlyHint": read_only, "openWorldHint": False}}


TOOLS = [
    tool("list_files", "List persistent project files in the isolated coding workspace.", {}, [], True),
    tool("read_text", "Read a UTF-8 source or text file from the coding workspace.",
         {"path": PATH_SCHEMA}, ["path"], True),
    tool("write_text", "Create or update a UTF-8 project file. To replace an existing file, set overwrite true. "
         "Files persist between tasks and can be used by run_python.",
         {"path": PATH_SCHEMA, "content": {"type": "string", "maxLength": MAX_FILE_BYTES},
          "overwrite": {"type": "boolean", "default": False}}, ["path", "content"], False),
    tool("run_python", "Actually execute a workspace .py file in an offline Linux sandbox with a read-only "
         "workspace and bounded temporary storage, time and memory. Returns real exit code and stdout/stderr. "
         "Use this to test code; use write_text to save outputs or fixes.", {"path": PATH_SCHEMA}, ["path"], True),
]
TOOL_BY_NAME = {item["name"]: item for item in TOOLS}


def path_parts(value):
    if not isinstance(value, str) or not 1 <= len(value) <= 256:
        raise ValueError("Invalid workspace path")
    parts = value.split("/")
    if len(parts) > 5 or any(not PATH_COMPONENT.fullmatch(part) for part in parts):
        raise ValueError("Use a relative path of up to five safe components")
    return parts


class Workspace:
    def __init__(self, root, bubblewrap):
        self.root = Path(root).resolve(strict=True)
        self.bubblewrap = Path(bubblewrap).resolve(strict=True)
        if not self.root.is_dir() or self.root.stat().st_uid != os.getuid():
            raise ValueError("Workspace must be an existing directory owned by this user")
        if self.root.stat().st_mode & 0o077:
            raise ValueError("Workspace directory must be private")

    @contextlib.contextmanager
    def locked(self):
        import fcntl

        lock_path = self.root.parent / ("." + self.root.name + ".lock")
        fd = os.open(lock_path, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, "r+b") as lock:
            fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
            yield

    def target(self, value):
        current = self.root
        for part in path_parts(value):
            current = current / part
            if current.is_symlink():
                raise ValueError("Symbolic links are not supported")
        return current

    def inventory(self):
        files = []
        count = 0
        size = 0
        for directory, dirs, names in os.walk(self.root, followlinks=False):
            for name in sorted(dirs + names):
                path = Path(directory) / name
                count += 1
                mode = path.lstat().st_mode
                if count > MAX_ENTRIES:
                    raise ValueError("Workspace entry limit exceeded")
                if stat.S_ISDIR(mode):
                    continue
                if not stat.S_ISREG(mode) or path.stat().st_nlink != 1:
                    raise ValueError("Workspace contains an unsupported entry")
                size += path.stat().st_size
                if size > MAX_WORKSPACE_BYTES:
                    raise ValueError("Workspace size limit exceeded")
                files.append({"path": path.relative_to(self.root).as_posix(),
                              "bytes": path.stat().st_size})
        return files, count, size

    def read_text(self, path):
        target = self.target(path)
        if not target.is_file():
            raise ValueError("Only regular workspace files are supported")
        fd = os.open(target, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(fd, "rb") as file:
            if not stat.S_ISREG(os.fstat(file.fileno()).st_mode) or os.fstat(file.fileno()).st_nlink != 1:
                raise ValueError("Only regular workspace files are supported")
            data = file.read(MAX_FILE_BYTES + 1)
        if len(data) > MAX_FILE_BYTES:
            raise ValueError("File is too large")
        return {"path": path, "content": data.decode("utf-8")}

    def write_text(self, path, content, overwrite=False):
        if not isinstance(content, str) or type(overwrite) is not bool:
            raise ValueError("Invalid write arguments")
        data = content.encode("utf-8")
        if len(data) > MAX_FILE_BYTES:
            raise ValueError("File exceeds the 64 KiB limit")
        target = self.target(path)
        _, count, size = self.inventory()
        if target.exists() and (not target.is_file() or not overwrite or target.stat().st_nlink != 1):
            raise ValueError("File already exists or is unsupported; explicit overwrite is required")
        old_size = target.stat().st_size if target.exists() else 0
        missing = sum(not part.exists() for part in (target, *target.parents) if part != self.root and self.root in part.parents)
        if count + missing > MAX_ENTRIES or size - old_size + len(data) > MAX_WORKSPACE_BYTES:
            raise ValueError("Workspace quota exceeded")
        target.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd, temporary = tempfile.mkstemp(dir=target.parent, prefix=".write-")
        try:
            with os.fdopen(fd, "wb") as file:
                file.write(data)
            os.replace(temporary, target)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)
        return {"path": path, "bytes": len(data), "saved": True}

    def run_python(self, path):
        target = self.target(path)
        if (target.suffix != ".py" or not target.is_file() or target.stat().st_nlink != 1
                or target.stat().st_size > MAX_FILE_BYTES):
            raise ValueError("Select an existing regular .py file")
        self.inventory()
        relative = target.relative_to(self.root).as_posix()
        working_dir = (Path("/workspace") / relative).parent.as_posix()
        with tempfile.TemporaryFile() as filter_file, tempfile.TemporaryFile() as stdout, tempfile.TemporaryFile() as stderr:
            write_process_filter(filter_file.fileno())
            filter_file.seek(0)
            cmd = ["/usr/bin/prlimit", "--as=134217728", "--cpu=5", "--fsize=262144", "--nofile=64", "--core=0", "--",
                   str(self.bubblewrap), "--unshare-all", "--unshare-user", "--disable-userns", "--assert-userns-disabled",
                   "--die-with-parent", "--new-session", "--cap-drop", "ALL", "--clearenv",
                   "--setenv", "PATH", "/usr/bin:/bin", "--setenv", "HOME", "/tmp", "--setenv", "TMPDIR", "/tmp",
                   "--ro-bind", "/usr", "/usr", "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib",
                   "--symlink", "usr/lib64", "/lib64", "--symlink", "usr/sbin", "/sbin", "--proc", "/proc", "--dev", "/dev",
                   "--size", "16777216", "--tmpfs", "/tmp", "--ro-bind", str(self.root), "/workspace",
                   "--chdir", working_dir, "--seccomp", str(filter_file.fileno()),
                   "/usr/bin/python3", "-B", "-E", "-s", "-S", "/workspace/" + relative]
            timed_out = False
            try:
                completed = subprocess.run(cmd, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr,
                                           pass_fds=(filter_file.fileno(),), timeout=12, check=False)
                exit_code = completed.returncode
            except subprocess.TimeoutExpired:
                exit_code = None
                timed_out = True
            stdout.seek(0)
            stderr.seek(0)
            out = stdout.read(MAX_OUTPUT_BYTES + 1)
            err = stderr.read(MAX_OUTPUT_BYTES + 1)
        return {"path": path, "exit_code": exit_code, "timed_out": timed_out,
                "stdout": out[:MAX_OUTPUT_BYTES].decode("utf-8", errors="replace"),
                "stderr": err[:MAX_OUTPUT_BYTES].decode("utf-8", errors="replace"),
                "output_truncated": len(out) > MAX_OUTPUT_BYTES or len(err) > MAX_OUTPUT_BYTES}


def write_process_filter(fd):
    """Install a kernel filter in the executed process: no descendant processes or namespaces."""
    library = ctypes.CDLL("libseccomp.so.2")
    library.seccomp_init.argtypes = [ctypes.c_uint32]
    library.seccomp_init.restype = ctypes.c_void_p
    library.seccomp_syscall_resolve_name.argtypes = [ctypes.c_char_p]
    library.seccomp_syscall_resolve_name.restype = ctypes.c_int
    library.seccomp_rule_add.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int, ctypes.c_uint]
    library.seccomp_rule_add.restype = ctypes.c_int
    library.seccomp_export_bpf.argtypes = [ctypes.c_void_p, ctypes.c_int]
    library.seccomp_export_bpf.restype = ctypes.c_int
    library.seccomp_release.argtypes = [ctypes.c_void_p]
    library.seccomp_release.restype = None
    context = library.seccomp_init(0x7FFF0000)  # SCMP_ACT_ALLOW
    if not context:
        raise RuntimeError("Unable to prepare execution filter")
    try:
        deny = 0x00050000 | errno.EPERM  # SCMP_ACT_ERRNO(EPERM)
        for name in (b"clone", b"clone3", b"fork", b"vfork", b"unshare", b"setns"):
            number = library.seccomp_syscall_resolve_name(name)
            if number < 0 or library.seccomp_rule_add(context, deny, number, 0) != 0:
                raise RuntimeError("Unable to install execution filter")
        if library.seccomp_export_bpf(context, fd) != 0:
            raise RuntimeError("Unable to export execution filter")
    finally:
        library.seccomp_release(context)


def dispatch(workspace, message):
    method = message.get("method")
    params = message.get("params", {})
    if method == "initialize":
        version = params.get("protocolVersion")
        return {"protocolVersion": version if version in PROTOCOL_VERSIONS else PROTOCOL_VERSIONS[0],
                "capabilities": {"tools": {}}, "serverInfo": {"name": "coding-workspace", "version": "1.0.0"}}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": TOOLS}
    if method != "tools/call":
        raise NotImplementedError
    name = params.get("name")
    args = params.get("arguments", {})
    if name not in TOOL_BY_NAME or not isinstance(args, dict):
        return tool_result({"error": "Unknown tool or invalid arguments"}, is_error=True)
    schema = TOOL_BY_NAME[name]["inputSchema"]
    if not set(schema["required"]) <= args.keys() or set(args) - schema["properties"].keys():
        return tool_result({"error": "Invalid tool arguments"}, is_error=True)
    try:
        with workspace.locked():
            if name == "list_files":
                files, count, size = workspace.inventory()
                result = {"files": files, "entries": count, "bytes": size}
            else:
                result = getattr(workspace, name)(**args)
        return tool_result(result)
    except (ValueError, RuntimeError) as error:
        return tool_result({"error": str(error)}, is_error=True)
    except (OSError, UnicodeError, TypeError):
        return tool_result({"error": "Workspace operation failed"}, is_error=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--workspace", required=True)
    parser.add_argument("--bubblewrap", required=True)
    arguments = parser.parse_args()
    workspace = Workspace(arguments.workspace, arguments.bubblewrap)
    serve(lambda message: dispatch(workspace, message))
