# 微信编程工作区

`coding_workspace.py` 提供四个 MCP 工具，用于在 VPS 上持久保存源码与文本，以及实际执行和测试 Python 代码。每次运行的模型与执行环境相互分离，Hermes 可以使用其他受限的公开查询工具获取资料。

| 工具 | 作用 |
| --- | --- |
| `list_files` | 查看工作区中已有的文件和大小。 |
| `read_text` | 读取工作区内的 UTF-8 文本。 |
| `write_text` | 新建源码或文本文件。覆盖已有文件需显式设置 `overwrite`。 |
| `run_python` | 在隔离环境实际运行 `.py` 文件，返回退出码、标准输出、标准错误及超时状态。 |

## 执行边界

- 工作区由专用普通账号持有，支持相对路径和子目录。路径组件使用英文字母、数字、下划线、点和连字符，拒绝路径越界、符号链接和硬链接。每个文件最多 64 KiB，工作区最多 4 MiB 和 96 个文件或目录条目。
- 使用 Linux Bubblewrap 挂载隔离用户目录、网络及进程命名空间。执行时工作区与 `/usr` 只读，临时 `/tmp` 最高 16 MiB，清除继承的环境变量，不挂载宿主用户目录。
- 执行由 `prlimit` 限制地址空间为 128 MiB、CPU 时间为 5 秒、单个输出文件为 256 KiB，墙钟超时为 12 秒。输出返回最多各 8 KiB。额外使用系统 libseccomp 过滤器禁用子进程和进一步的命名空间操作。测试代码可通过 `write_text` 另行持久化成果。
- 当前运行环境使用系统 Python 3.11 标准库。远程依赖安装、复杂构建、联网运行、附件上传下载及跨会话长任务另行扩展。

## 配置模板

将两份 Python 源文件放在同一受限的应用目录，并通过 Debian 可信包索引或已有适用环境准备 Bubblewrap。创建专用私有工作区目录。示例中路径均为占位符。

```yaml
mcp_servers:
  coding_workspace:
    command: /usr/bin/python3
    args:
      - /path/to/coding-mcp/coding_workspace.py
      - --workspace
      - /path/to/private-workspace
      - --bubblewrap
      - /path/to/bwrap
    timeout: 20
    idle_timeout_seconds: 120
platform_toolsets:
  weixin:
    - web
    - mcp-github_public
    - mcp-coding_workspace
```

部署前在 Linux 上运行 `PAL_TEST_BWRAP=/path/to/bwrap python3 -m unittest discover -s tests -v`，验证实际沙箱及路径边界。随后真实调用 MCP 工具保存代码、执行测试，再通过 `hermes tools list --platform weixin` 核对入口权限。切换到新微信会话后可以请求具体编程任务并核对其执行证据。

私有工作区与已保存项目源码需要独立纳入加密备份；迁移时重建执行环境及限额，验证路径和命令，再恢复工作区数据。 [Bubblewrap 项目说明](https://github.com/containers/bubblewrap/blob/main/README.md)
