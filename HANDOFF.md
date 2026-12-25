# 任务交接

## 当前上下文

截至 2026-12-25（北京时间），项目处于 Phase 2。Hermes CLI `v1.0.5`、OpenCode Go 模型 `deepseek-v4.1-flash`、常驻 Gateway、个人微信双向问答、GitHub、网页查询、Home Channel、Memory、Skills、Cron 与 SubAgent 专项均有实际验收记录。微信仅授权扫码归属账号私聊，群聊关闭，目前配置公开网页查询、GitHub 公开只读 MCP 和隔离编程工作区 MCP。微信网页真实搜索与抓取已核对，编程工作区 9 项 Linux 测试和持久文件复跑通过，尚待手机实际编程任务及忙时排队顺序专项验证。两条定时任务执行账本均已确认服务端投递。备用 SSH 可用，代理服务基线通过复查。Restic 合成数据恢复演练通过，生产异地加密备份和 Phase 3 DSH 独立部署方案已准备，尚未安装 DSH。证据与时间见 [PROGRESS.md](PROGRESS.md)。

| 位置 | 用途 |
| --- | --- |
| [PROGRESS.md](PROGRESS.md) | 已验证的时间、证据、阻塞和验收状态。 |
| [docs/docker-network-assessment.md](docs/docker-network-assessment.md) | Docker 网络风险、保护范围和试点回滚框架。 |
| [docs/wechat-task-workflow.md](docs/wechat-task-workflow.md) | 微信任务入口、VPS 执行、分批工具权限与验收计划。 |
| [docs/backup-recovery-plan.md](docs/backup-recovery-plan.md) | 合成恢复实测及生产加密备份范围、恢复与审批顺序。 |
| [agents/deepseek-harness/DEPLOYMENT.md](agents/deepseek-harness/DEPLOYMENT.md) | Phase 3 官方版本预检、独立账号、模型接入、Web/ACP 与资源验收方案。 |
| [ROADMAP.md](ROADMAP.md) | 七阶段路线。 |
| [learning/01-ssh-tailscale-docker.md](learning/01-ssh-tailscale-docker.md) | 本阶段学习和实验。 |
| [learning/02-hermes-cli-and-processes.md](learning/02-hermes-cli-and-processes.md) | CLI 安装与进程的入门实验。 |
| [learning/03-hermes-gateway-and-weixin.md](learning/03-hermes-gateway-and-weixin.md) | Gateway 常驻、微信授权及验收实验。 |
| [learning/04-hermes-memory-skills-cron-subagent.md](learning/04-hermes-memory-skills-cron-subagent.md) | 四项 Hermes 专项的概念、实际验收和入门实验。 |
| [skills/personal-ai-lab-status-summary/SKILL.md](skills/personal-ai-lab-status-summary/SKILL.md) | 已通过真实 Hermes 调用验证的公共 Skill 源文件。 |
| [integrations/mcp/README.md](integrations/mcp/README.md) | GitHub 公开只读搜索工具、配置模板、部署及验收顺序。 |
| [integrations/mcp/coding-workspace.md](integrations/mcp/coding-workspace.md) | 隔离编程工具、限额、配置模板、部署和验收方法。 |
| [tests/test_github_public_search.py](tests/test_github_public_search.py) | 查询工具的类型、权限及 MCP 握手测试。 |
| 操作电脑的私有临时目录 | 原始 SSH 巡检证据。通过当地会话核对退出码、结束标记和各检查段。归档时仅提取脱敏事实。 |

## 接手顺序

1. **AUTO / APPROVAL** 本机网络当前对 Tailscale 协调服务器的机器接口返回 URL 过滤页面，用户暂无法切换网络且未批准本机服务配置变更。用户另行批准公网 SSH。公网直连被重置，已有本机代理经 HTTP CONNECT 可建立到原 VPS 的 SSH 通道。私有临时目录保留了本轮连接辅助脚本和既有巡检记录。使用专用账号和已登记的 SSH 身份、批处理和已知主机密钥校验，核对目标与权限。需要管理员操作时使用原有通道并取得相应授权。
2. **AUTO** 已验证 `opencode-go` 的默认模型配置及真实回复。后续使用现有受限凭证，无需用户重复录入。对模型请求保留小规模测试和用量记录，项目档案仅记录脱敏结果。 [OpenCode Hermes 接入文档](https://opencode.ai/docs/console/harnesses/hermes/)
3. **AUTO / LAB** 微信双向问答、[GitHub 只读查询](integrations/mcp/README.md)、公开网页查询及两次 Cron 服务端投递已验收。接手后核对用户发起的编程请求、实际 `write_text` 和 `run_python` 输出，以及忙碌时第二条消息的顺序。后台服务使用 `systemctl --user status hermes-gateway.service`、实时工作状态及平台连接记录检查。 [Hermes 微信文档](https://hermesagent.com/docs/user-guide/messaging/weixin)
4. **AUTO / LAB** Memory、Skills、Cron 与 SubAgent 已完成小规模专项。[编程工作区 MCP](integrations/mcp/coding-workspace.md) 已通过 Linux 沙箱测试及 CLI 真实编程任务，微信入口配置已完成，通用终端和原生文件工具仍关闭。原生记忆、会话、任务账本、工作区和测试产物均保留于专用用户私有目录。按 [微信任务工作流](docs/wechat-task-workflow.md) 继续附件/PDF、结果文件回传、GitHub 官方 MCP 和媒体能力。用量与实测资源见 [PROGRESS.md](PROGRESS.md)。
5. **AUTO / APPROVAL** 按[加密备份恢复方案](docs/backup-recovery-plan.md) 在用户确认独立目的地和口令托管后创建生产快照，执行隔离恢复。按[DSH 独立部署方案](agents/deepseek-harness/DEPLOYMENT.md) 取得新普通账号及必要权限授权，固定官方软件版本，复查资源、端口与模型兼容性，独立验收。高风险变更、服务中断和开机恢复演练按规则批准。继续验证 Xray、x-ui 与 Cloudflared 的应用端到端链路。
