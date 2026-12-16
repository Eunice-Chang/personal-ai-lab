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

下一个实验是在配置 OpenCode Go 后发起一次最小请求。到那时，本机 Windows 发出 SSH 命令，VPS 执行 Hermes，模型服务返回回答。
