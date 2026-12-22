# 从微信理解 Gateway 和后台服务

1. **Gateway 是什么？** Hermes 的消息网关负责接收用户消息、创建或恢复会话，并将回复送回对应的消息渠道。微信插件使用腾讯 iLink 的长轮询接口接收消息。 [官方微信指南](https://hermesagent.com/docs/user-guide/messaging/weixin)
2. **为什么需要 systemd？** systemd 在 Linux 上负责管理服务的生命周期。用户级服务让普通账号自行管理 Hermes。Linger 使用户的服务管理器能在注销后运行，并在系统启动时启动。实际服务器重启恢复要另外测试。 [Gateway 服务管理](https://hermesagent.com/docs/user-guide/messaging)
3. **消息怎样流动？** 用户在微信发送消息，腾讯的 iLink 接口将消息提供给 VPS 上的插件。Gateway 读取它、验证用户授权，再让 Hermes 调用 OpenCode Go，最后通过微信插件发送回复。
4. **此次权限如何设置？** 只允许扫码归属账号私聊，关闭群聊并限制初始微信工具集。配置后还读取实际工具列表，确认工具数为 0。后续根据明确的远程任务逐步增加能力。 [官方插件](https://hermesagent.com/marketplace/weixin)
5. **这次实际完成了什么？** 已启用 Linger、运行用户级 Gateway、完成微信扫码认证及连接检查。详见 [PROGRESS.md](../PROGRESS.md)。
6. **怎样验证与排障？** 用 `systemctl --user is-active hermes-gateway.service` 确认进程，再用 `hermes gateway status` 检查网关状态。手机发一条简短消息，检查是否收到模型回复。若进程正常而消息失败，查看平台连接、账号授权、模型调用及发送日志的相应环节。
7. **未来怎样迁移？** 在新主机恢复专用用户和 Hermes 运行环境，恢复独立的加密数据备份或重新扫码登录。确认默认模型、微信权限、Gateway 监听范围，然后进行实际消息测试。

## 一分钟实验

在已授权的机器人聊天中发送 `请只回复 WX_LAB_OK`。观察手机回复。关闭本机 SSH 后重复一次简短测试，理解 Gateway 后台服务与一次性 CLI 进程的生命周期。
