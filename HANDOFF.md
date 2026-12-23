# 任务交接

## 当前上下文

截至 2026-12-23（北京时间），项目处于 Phase 2，优先修复微信工具调用。前一日已验证 Hermes CLI `v1.0.5`、OpenCode Go 模型 `deepseek-v4.1-flash`、普通账号的常驻 Gateway 和个人微信双向问答。Weixin 官方插件 `v2.0.3` 当时已连接，仅授权扫码归属的微信账号私聊，群聊关闭，初始工具集为空。今日已完成本地只读 GitHub MCP 工具开发、4 项自动测试及真实 GitHub REST API 查询。由于本机 Tailnet 客户端处于 `NoState`，SSH 通道阻塞，VPS 配置和实际微信任务验收尚未执行。Home Channel、开机恢复、其余专项能力和加密备份恢复仍待安排。证据与时间见 [PROGRESS.md](PROGRESS.md)。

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

1. **AUTO / APPROVAL** 本机网络当前对 Tailscale 协调服务器的机器接口返回 URL 过滤页面，用户暂无法切换网络且未批准本机服务配置变更。恢复可访问协调服务器的网络后，从本机私有巡检记录获取专用账号和已登记的 SSH 身份，以它们建立非交互 SSH。启用批处理并通过已知主机密钥确认目标，使用 `whoami`、`hostname` 和 `id` 核对账号与分组。需要管理员操作时使用原有通道，并按任务取得相应授权。
2. **AUTO** 已验证 `opencode-go` 的默认模型配置及真实回复。后续使用现有受限凭证，无需用户重复录入。对模型请求保留小规模测试和用量记录，项目档案仅记录脱敏结果。 [OpenCode Hermes 接入文档](https://opencode.ai/docs/console/harnesses/hermes/)
3. **AUTO / LAB** 微信双向问答已验证，初始工具权限保持空列表。用户可在已授权的微信私聊发送 `/sethome`，在后续安排主动通知前核对 Home Channel 的归属和真实投递。后台服务用 `systemctl --user status hermes-gateway.service` 查看，微信平台使用运行状态及日志核对。 [Hermes 微信文档](https://hermesagent.com/docs/user-guide/messaging/weixin)
4. **AUTO / LAB / APPROVAL** SSH 恢复后优先按 [GitHub 只读工具接入计划](integrations/mcp/README.md) 执行，重查运行基线，备份配置并验证实际微信工具权限、MCP 热加载以及默认模型的结构化工具调用。之前确认 DeepSeek 回复存在原始 DSML 标记，且没有工具执行记录，须通过真实微信查询验证修复。如现有模型仍出现协议问题，使用当前套餐内模型进行小规模兼容性测试。需要用户手机完成最终查询测试或批准服务中断时通知用户。随后安排 Memory、Skills、定时和 SubAgent 测试。附加管理界面或高风险系统网络变更另行取得对应授权。备份恢复另行安排现有数据保护、私有加密存储和隔离恢复。继续验证 Xray、x-ui 与 Cloudflared 的应用端到端链路。
