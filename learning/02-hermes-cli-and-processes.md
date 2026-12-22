# 从 Hermes CLI 理解安装、进程和服务

1. **安装是什么？** 安装把程序、所需依赖和启动命令准备好。Hermes 的 Linux 源码安装方式使用项目管理的 Python 和其他依赖，并在用户目录提供启动命令。 [Hermes 官方安装指南](https://hermesagent.com/docs/getting-started/installation)
2. **进程是什么？** 运行一条命令时，操作系统为这次执行创建进程。运行 `hermes --version` 会启动一次很短的 Hermes 进程，打印版本后结束。 [Hermes CLI 参考](https://hermesagent.com/docs/reference/cli-commands)
3. **服务是什么？** 后台服务可以持续运行，并由服务管理器负责启动和停止。Hermes 的 Gateway 是可以独立设置的后台入口，适合后续接入消息渠道。 [Hermes 官方安装指南](https://hermesagent.com/docs/getting-started/installation)
4. **它们在项目中如何配合？** SSH 连接 VPS，Linux 普通账号运行 Hermes，Hermes 再根据配置调用模型供应商。当以后接入消息渠道时，Gateway 会接收消息，再交给 Hermes 处理。
5. **这次怎么验收？** 先核对主机与用户，再运行 `hermes --version` 和 `hermes --help`。用诊断命令检查运行时和配置。版本、环境诊断和真实模型响应分别记录在 [PROGRESS.md](../PROGRESS.md)。
6. **怎么排查？** 如果提示 `command not found`，先用 `whoami`、`hostname` 和 `command -v hermes` 检查账号、主机和启动命令搜索路径。如果帮助能打开，模型请求却失败，就查看模型配置和认证状态。
7. **怎么迁移？** 在新主机按已验证的版本和安装方式重建程序与依赖。再恢复需要保留的配置、记忆、技能和会话。包含密钥的备份使用单独的加密存储。 [Hermes 安装与迁移说明](https://hermesagent.com/docs/getting-started/installation)

## 一分钟实验

在已登录 VPS 专用普通账号的窗口运行 `hermes --version`。等它打印版本并回到提示符后，判断这次进程是否仍在运行。然后运行 `command -v hermes`，看看系统从哪个位置找到了启动命令。

## 模型调用实验

2026-12-22 已通过真实请求验收。本机 Windows 发出 SSH 命令，VPS 执行 Hermes，OpenCode Go 向 `deepseek-v4.1-flash` 路由请求并返回 `LAB_OK`。Hermes 报告输入 603 tokens、输出 3 tokens，共 606 tokens，约 22.4 秒，工具调用为 0。一次简短提问也可能带上 Agent 的系统指令，因此输入 tokens 包含 Agent 发送的上下文。 [验收记录](../PROGRESS.md)

API Key 表示程序的访问授权，模型服务检查它后决定是否接受请求。这里的凭证保存在专用账号的受限配置文件内。迁移时需要从经授权的私有备份恢复或重新授权。 [OpenCode Hermes 接入说明](https://opencode.ai/docs/console/harnesses/hermes/)

下一次实验可用相同默认模型完成一次带工具的简单任务，观察模型提出调用、Hermes 执行工具及最终回答的三个环节。
