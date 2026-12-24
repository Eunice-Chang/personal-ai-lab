import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from integrations.mcp.coding_workspace import Workspace, path_parts, dispatch, MAX_FILE_BYTES


class PathTests(unittest.TestCase):
    def test_relative_paths(self):
        self.assertEqual(path_parts("demo/main.py"), ["demo", "main.py"])
        for path in ("", "/etc/passwd", "../x", "a/../x", "a//b", ".env", "a\\b", "a/b/c/d/e/f"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                path_parts(path)


@unittest.skipUnless(sys.platform.startswith("linux"), "Linux filesystem and sandbox")
class WorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "workspace"
        self.root.mkdir(mode=0o700)
        self.bwrap = os.environ.get("PAL_TEST_BWRAP") or shutil.which("bwrap")
        self.workspace = Workspace(self.root, self.bwrap or "/usr/bin/python3")

    def test_create_read_list_and_overwrite(self):
        self.workspace.write_text("project/main.py", "print(1)")
        self.assertEqual(self.workspace.read_text("project/main.py")["content"], "print(1)")
        self.assertEqual(self.workspace.inventory()[0], [{"path": "project/main.py", "bytes": 8}])
        with self.assertRaises(ValueError):
            self.workspace.write_text("project/main.py", "print(2)")
        self.workspace.write_text("project/main.py", "print(2)", overwrite=True)
        self.assertEqual(self.workspace.read_text("project/main.py")["content"], "print(2)")

    def test_rejects_traversal_symlinks_and_oversized_files(self):
        outside = Path(self.temp.name) / "secret.txt"
        outside.write_text("private")
        (self.root / "link.txt").symlink_to(outside)
        with self.assertRaises(ValueError):
            self.workspace.read_text("link.txt")
        with self.assertRaises(ValueError):
            self.workspace.write_text("../secret.txt", "bad", overwrite=True)
        with self.assertRaises(ValueError):
            self.workspace.write_text("large.txt", "x" * (MAX_FILE_BYTES + 1))
        self.assertEqual(outside.read_text(), "private")

    def test_unknown_arguments(self):
        result = dispatch(self.workspace, {"method": "tools/call", "params": {
            "name": "run_python", "arguments": {"path": "project/main.py", "command": "id"}}})
        self.assertTrue(result["isError"])

    def test_real_sandbox(self):
        if not self.bwrap:
            self.skipTest("Bubblewrap unavailable")
        self.workspace.write_text("project/main.py", """import os, pathlib, resource
assert not pathlib.Path('/home').exists()
assert os.statvfs('/workspace').f_flag & os.ST_RDONLY
assert len(pathlib.Path('/proc/net/route').read_text().splitlines()) == 1
assert not any('API_KEY' in key for key in os.environ)
assert resource.getrlimit(resource.RLIMIT_AS)[0] == 134217728
assert resource.getrlimit(resource.RLIMIT_CPU)[0] == 5
assert os.statvfs('/tmp').f_blocks * os.statvfs('/tmp').f_frsize <= 16777216
try:
    os.fork()
except PermissionError:
    pass
else:
    raise AssertionError('Process creation was not blocked')
pathlib.Path('/tmp/output.txt').write_text('temporary')
print('SANDBOX_OK')
""")
        result = self.workspace.run_python("project/main.py")
        self.assertEqual(result["exit_code"], 0, result)
        self.assertEqual(result["stdout"].strip(), "SANDBOX_OK")
        self.assertFalse((self.root / "output.txt").exists())


if __name__ == "__main__":
    unittest.main()
