# 任务交接

## 当前上下文

截至 2026-12-23（北京时间），项目处于 Phase 2，优先修复微信工具调用。前一日已验证 Hermes CLI `v1.0.5`、OpenCode Go 模型 `deepseek-v4.1-flash`、普通账号的常驻 Gateway 和个人微信双向问答。Weixin 官方插件 `v2.0.3` 已连接，仅授权扫码归属的微信账号私聊，群聊关闭。今日完成 GitHub 公开仓库 MCP 工具开发和部署，4 项本地自动测试、VPS 真实 API 查询、Hermes 真实结构化调用及微信工具权限复核均通过。本机 Tailnet 客户端连接异常，用户授权使用公网 SSH，在现有本机代理经 HTTP CONNECT 建立备用 SSH 通道并通过已知主机密钥验证。当前待微信手机端到端查询验收。Home Channel、开机恢复、其余专项能力和加密备份恢复仍待安排。证据与时间见 [PROGRESS.md](PROGRESS.md)。

| 位置 | 用途 |
| --- | --- |
| [PROGRESS.md](PROGRESS.md) | 已验证的时间、证据、阻塞和验收状态。 |
| [docs/docker-network-assessment.md](docs/docker-network-assessment.md) | Docker 网络风险、保护范围和试点回滚框架。 |
| [ROADMAP.md](ROADMAP.md) | 七阶段路线。 |
| [learning/01-ssh-tailscale-docker.md](learning/01-ssh-tailscale-docker.md) | 本阶段学习和实验。 |
| [learning/02-hermes-cli-and-processes.md](learning/02-hermes-cli-and-processes.md) | CLI 安装与进程的入门实验。 |
| [learning/03-hermes-gateway-and-weixin.md](learning/03-hermes-gateway-and-weixin.md) | Gateway 常驻、微信授权及验收实验。 |
| [integrations/mcp/README.md](integrations/mcp/README.md) | GitHub 公开只读搜索工具、配置模板、部署及验收顺序。 |
| [tests/test_github_public_search.py](tests/test_github_public_search.py) | 查询工具的类型、权限及 MCP 握手测试。 |
| 操作电脑的私有临时目录 | 原始 SSH 巡检证据。通过当地会话核对退出码、结束标记和各检查段。归档时仅提取脱敏事实。 |

## 接手顺序

1. **AUTO / APPROVAL** 本机网络当前对 Tailscale 协调服务器的机器接口返回 URL 过滤页面，用户暂无法切换网络且未批准本机服务配置变更。用户另行批准公网 SSH。公网直连被重置，已有本机代理经 HTTP CONNECT 可建立到原 VPS 的 SSH 通道。私有临时目录保留了本轮连接辅助脚本和既有巡检记录。使用专用账号和已登记的 SSH 身份、批处理和已知主机密钥校验，核对目标与权限。需要管理员操作时使用原有通道并取得相应授权。
2. **AUTO** 已验证 `opencode-go` 的默认模型配置及真实回复。后续使用现有受限凭证，无需用户重复录入。对模型请求保留小规模测试和用量记录，项目档案仅记录脱敏结果。 [OpenCode Hermes 接入文档](https://opencode.ai/docs/console/harnesses/hermes/)
3. **AUTO / LAB** 微信双向问答已验证，微信工具权限已从纯对话调整为只读 GitHub 查询。用户可在已授权的微信私聊发送 `/sethome`，在后续安排主动通知前核对 Home Channel 的归属和真实投递。后台服务用 `systemctl --user status hermes-gateway.service` 查看，微信平台使用运行状态及日志核对。 [Hermes 微信文档](https://hermesagent.com/docs/user-guide/messaging/weixin)
4. **AUTO / LAB / APPROVAL** [GitHub 只读工具](integrations/mcp/README.md) 已部署并完成 CLI 模型调用、实际工具结果、最终链接和微信平台工具范围验证。用户已被请求在微信新会话发出小规模仓库搜索。接手后优先核对手机回复及 Weixin 会话中对应的实际结构化调用、工具结果与最终答复，记录端到端验收状态。如有异常检查会话工具刷新和模型兼容性，再作最小必要修复。随后安排 Memory、Skills、定时和 SubAgent 测试。附加管理界面或高风险系统网络变更另行取得对应授权。备份恢复另行安排现有数据保护、私有加密存储和隔离恢复。继续验证 Xray、x-ui 与 Cloudflared 的应用端到端链路。
