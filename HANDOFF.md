# 任务交接

## 当前上下文

截至 2026-12-22（北京时间），项目处于 Phase 2。专用普通账号的非交互 SSH 已通过验收，Hermes CLI `v1.0.5` 已安装。OpenCode Go 凭证配置、真实模型调用和默认模型持久化均通过验收，默认模型为 `deepseek-v4.1-flash`。已停止测试启动的临时 Gateway，现有网络服务通过基础回归。后台消息入口、微信及加密备份恢复仍待部署。证据与时间见 [PROGRESS.md](PROGRESS.md)。

| 位置 | 用途 |
| --- | --- |
| [PROGRESS.md](PROGRESS.md) | 已验证的时间、证据、阻塞和验收状态。 |
| [docs/docker-network-assessment.md](docs/docker-network-assessment.md) | Docker 网络风险、保护范围和试点回滚框架。 |
| [ROADMAP.md](ROADMAP.md) | 七阶段路线。 |
| [learning/01-ssh-tailscale-docker.md](learning/01-ssh-tailscale-docker.md) | 本阶段学习和实验。 |
| [learning/02-hermes-cli-and-processes.md](learning/02-hermes-cli-and-processes.md) | CLI 安装与进程的入门实验。 |
| 操作电脑的私有临时目录 | 原始 SSH 巡检证据。通过当地会话核对退出码、结束标记和各检查段。归档时仅提取脱敏事实。 |

## 接手顺序

1. **AUTO** 从本机私有巡检记录获取专用账号和已登记的 SSH 身份，以它们建立非交互 SSH。启用批处理并通过已知主机密钥确认目标，使用 `whoami`、`hostname` 和 `id` 核对账号与分组。需要管理员操作时使用原有通道，并按任务取得相应授权。
2. **AUTO** 已验证 `opencode-go` 的默认模型配置及真实回复。后续使用现有受限凭证，无需用户重复录入。对模型请求保留小规模测试和用量记录，项目档案仅记录脱敏结果。 [OpenCode Hermes 接入文档](https://opencode.ai/docs/console/harnesses/hermes/)
3. **AUTO / APPROVAL** 核实 Gateway 常驻的官方方式、资源占用和私有访问方案，准备变更范围、备份与回滚。获批后重新采集主机基线，逐项核对监听、服务状态及消息入口。微信授权或扫码由用户完成。继续安排 Xray、x-ui 和 Cloudflared 的应用端到端链路验收。 [Hermes 安装文档](https://hermesagent.com/docs/getting-started/installation)
4. **LAB / LEARN** 练习一次简短模型问答，并在后续用小任务验证 Memory、Skills 和定时执行。备份密钥保管方案获批后演示隔离恢复，以数据和权限通过校验为验收条件。
