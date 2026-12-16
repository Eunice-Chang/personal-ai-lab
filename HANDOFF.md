# 任务交接

## 当前上下文

截至 2026-12-16（北京时间），项目处于 Phase 2。专用普通账号的非交互 SSH 已通过验收，Hermes CLI 稳定版 `v1.0.5` 已安装。版本、帮助、运行时包及原有网络服务均通过检查。全量诊断的待办是模型和工具凭证，后台 Gateway 尚待部署。已核实的事实见 [PROGRESS.md](PROGRESS.md)。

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
2. **APPROVAL / AUTO** VPS 已通过 OpenCode Go 公共目录探测，下一项是由用户在私有 SSH 终端录入已有 Go 凭证。用该凭证核对可访问的模型，完成一次限轮次的 `opencode-go` 实际调用，再将通过验证的模型设为默认值。项目档案仅记录模型、结果与耗时。订阅或支付由用户决定。 [Hermes 提供商文档](https://hermesagent.com/docs/integrations/providers)
3. **AUTO** 安装的 Hermes 程序位于专用账号的默认数据目录，使用已验证的官方用户级安装路径。系统包清单、服务基线和用户 shell 文件备份保留在 VPS 的受限位置。之后启用 Gateway 前先重新采集基线，核对监听范围，继续验收 Xray、x-ui 和 Cloudflared 的应用端到端链路。 [Hermes 安装文档](https://hermesagent.com/docs/getting-started/installation)
4. **LAB / LEARN** 用 `hermes --version` 查看版本，然后练习分辨 SSH 登录、CLI 进程与后台 Gateway。配置模型后再做一次最小问答。备份密钥保管方案获批后演示隔离恢复，以数据和权限通过校验为验收条件。
