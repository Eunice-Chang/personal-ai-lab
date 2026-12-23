# 从微信理解 Gateway 和后台服务

1. **Gateway 是什么？** Hermes 的消息网关负责接收用户消息、创建或恢复会话，并将回复送回对应的消息渠道。微信插件使用腾讯 iLink 的长轮询接口接收消息。 [官方微信指南](https://hermesagent.com/docs/user-guide/messaging/weixin)
2. **为什么需要 systemd？** systemd 在 Linux 上负责管理服务的生命周期。用户级服务让普通账号自行管理 Hermes。Linger 使用户的服务管理器能在注销后运行，并在系统启动时启动。实际服务器重启恢复要另外测试。 [Gateway 服务管理](https://hermesagent.com/docs/user-guide/messaging)
3. **消息怎样流动？** 用户在微信发送消息，腾讯的 iLink 接口将消息提供给 VPS 上的插件。Gateway 读取它、验证用户授权，再让 Hermes 调用 OpenCode Go，最后通过微信插件发送回复。
4. **此次权限如何设置？** 只允许扫码归属账号私聊，关闭群聊并限制初始微信工具集。配置后还读取实际工具列表，确认工具数为 0。后续根据明确的远程任务逐步增加能力。 [官方插件](https://hermesagent.com/marketplace/weixin)
5. **这次实际完成了什么？** 已启用 Linger、运行用户级 Gateway、完成微信扫码认证与双向问答。手机端收到 `WX_LAB_OK` 的回复，同时服务器记录了实际模型及一次 API 调用。详见 [PROGRESS.md](../PROGRESS.md)。
6. **怎样验证与排障？** 用 `systemctl --user is-active hermes-gateway.service` 确认进程，再用 `hermes gateway status` 检查网关状态。手机发一条简短消息，检查是否收到模型回复。若进程正常而消息失败，查看平台连接、账号授权、模型调用及发送日志的相应环节。
7. **未来怎样迁移？** 在新主机恢复专用用户和 Hermes 运行环境，恢复独立的加密数据备份或重新扫码登录。确认默认模型、微信权限、Gateway 监听范围，然后进行实际消息测试。

## 一分钟实验

本次实验在已授权的机器人聊天中发送 `请只回复 WX_LAB_OK`，手机实际收到回复。可以在关闭本机 SSH 后重复一次简短测试，理解 Gateway 后台服务与一次性 CLI 进程的生命周期。

## Home Channel

Home Channel 指定定时任务结果和主动消息的默认收件会话。普通问答已有自己的回复会话。把当前已授权的微信私聊设为默认会话时，可以发送 `/sethome`。主动任务仍需要单独配置，使用微信投递时还应验证消息实际收到。 [Hermes 定时任务文档](https://hermesagent.com/docs/user-guide/features/cron) · [Weixin 插件说明](https://hermesagent.com/marketplace/weixin)

## 识别工具调用与普通模型回复

DeepSeek V4.1 使用 DSML 格式表达工具调用。正常调用需要模型服务和 Hermes 对接层把请求解析成结构化工具调用，Hermes 执行已授权工具后，再把结果交给模型组织答案。若用户收到带有 DSML 标记的原始文本，需要检查结构化调用和工具结果记录。本阶段的一次微信回复经服务器复核，原始标记存在，但没有工具执行记录。 [DeepSeek 官方编码说明](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/encoding/README.md)

## 用 MCP 为 Agent 增加一个工具

MCP（Model Context Protocol）规定了 Agent 如何发现工具、提交工具参数和接收结果。它位于 Hermes 与外部工具之间。以 GitHub 仓库查询为例，理想的完整链路是：微信收到任务 → Hermes 请求模型 → 模型提出结构化搜索调用 → Hermes 经 MCP 请求 GitHub 查询工具 → 工具调用公开 API → 查询结果返回 Hermes 和模型 → 微信收到带链接的答复。

已开发、部署并测试 [GitHub 公开仓库搜索工具](../integrations/mcp/README.md)，它只访问一个公开搜索入口，无需 GitHub 凭证。使用 stdio 时，Hermes 通过子进程的标准输入和标准输出交换消息，无需额外的宿主机监听端口。实际 Hermes CLI 模型调用先发现、描述工具，再调用 GitHub 搜索，取得结果后生成了带真实链接的回复。迁移时可将工具源文件、依赖说明和配置模板一起迁移，再验证新的 Python 路径和网络访问。

**LAB（已通过手机端验收）** 本次用户在微信新会话发出需要实时结果的仓库搜索请求，确认机器人返回正常推荐。服务器同时记录 3 次实际搜索、30 个仓库结果及最终自然语言回复，3 个推荐项目的链接和 Star 数精确匹配。若 API 报错，核对网络、工具返回的 HTTP 状态；若没有结构化调用，检查工具列表和模型兼容性。 [MCP 规范](https://modelcontextprotocol.io/specification/2025-11-25)
