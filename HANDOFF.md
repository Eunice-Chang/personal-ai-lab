# 任务交接

## 当前上下文

截至 2026-12-22（北京时间），项目处于 Phase 2。Hermes CLI `v1.0.5` 及 OpenCode Go 模型 `deepseek-v4.1-flash` 已验收。已启用专用普通账号的 Linger 和用户级 systemd Gateway。Weixin 官方插件 `v2.0.3` 完成二维码认证，平台状态 `connected`，仅允许扫码归属的微信账号私聊，群聊关闭，初始工具集为空。现有网络服务通过基础回归。微信双向消息测试、开机恢复及加密备份恢复仍待验收。证据与时间见 [PROGRESS.md](PROGRESS.md)。

| 位置 | 用途 |
| --- | --- |
| [PROGRESS.md](PROGRESS.md) | 已验证的时间、证据、阻塞和验收状态。 |
| [docs/docker-network-assessment.md](docs/docker-network-assessment.md) | Docker 网络风险、保护范围和试点回滚框架。 |
| [ROADMAP.md](ROADMAP.md) | 七阶段路线。 |
| [learning/01-ssh-tailscale-docker.md](learning/01-ssh-tailscale-docker.md) | 本阶段学习和实验。 |
| [learning/02-hermes-cli-and-processes.md](learning/02-hermes-cli-and-processes.md) | CLI 安装与进程的入门实验。 |
| [learning/03-hermes-gateway-and-weixin.md](learning/03-hermes-gateway-and-weixin.md) | Gateway 常驻、微信授权及验收实验。 |
| 操作电脑的私有临时目录 | 原始 SSH 巡检证据。通过当地会话核对退出码、结束标记和各检查段。归档时仅提取脱敏事实。 |

## 接手顺序

1. **AUTO** 从本机私有巡检记录获取专用账号和已登记的 SSH 身份，以它们建立非交互 SSH。启用批处理并通过已知主机密钥确认目标，使用 `whoami`、`hostname` 和 `id` 核对账号与分组。需要管理员操作时使用原有通道，并按任务取得相应授权。
2. **AUTO** 已验证 `opencode-go` 的默认模型配置及真实回复。后续使用现有受限凭证，无需用户重复录入。对模型请求保留小规模测试和用量记录，项目档案仅记录脱敏结果。 [OpenCode Hermes 接入文档](https://opencode.ai/docs/console/harnesses/hermes/)
3. **LAB / AUTO** 微信账号已授权。请用户在对应的微信机器人聊天内发送 `请只回复 WX_LAB_OK`，检查 Gateway 收到的测试事件、Hermes 会话及实际回复。初始工具权限保持空列表。后台服务使用 `systemctl --user status hermes-gateway.service` 检查，微信平台使用运行状态及日志核对。 [Hermes 微信文档](https://hermesagent.com/docs/user-guide/messaging/weixin)
4. **AUTO / APPROVAL** 双向消息验收后，逐项安排 Memory、Skills、定时和 SubAgent 的小任务测试。若需开放微信工具、附加管理界面或变更系统网络，参考已验证的配置，取得对应授权。备份恢复另行安排现有数据保护、私有加密存储和隔离恢复。继续验证 Xray、x-ui 与 Cloudflared 的应用端到端链路。
