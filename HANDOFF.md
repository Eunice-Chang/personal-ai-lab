# 任务交接

## 当前上下文

截至 2026-12-16（北京时间），项目处于 Phase 1.2。21:58 完成 VPS 只读巡检，22:26 完成专用普通账号的公钥登记与独立非交互登录。该账号没有 sudo 授权，仅属于自己的组。原有管理员 SSH 通道和既有网络服务通过基础回归。已核实的事实与状态见 [PROGRESS.md](PROGRESS.md)。

| 位置 | 用途 |
| --- | --- |
| [PROGRESS.md](PROGRESS.md) | 已验证的时间、证据、阻塞和验收状态。 |
| [docs/docker-network-assessment.md](docs/docker-network-assessment.md) | Docker 网络风险、保护范围和试点回滚框架。 |
| [ROADMAP.md](ROADMAP.md) | 七阶段路线。 |
| [learning/01-ssh-tailscale-docker.md](learning/01-ssh-tailscale-docker.md) | 本阶段学习和实验。 |
| 操作电脑的私有临时目录 | 原始 SSH 巡检证据。通过当地会话核对退出码、结束标记和各检查段。归档时仅提取脱敏事实。 |

## 接手顺序

1. **AUTO** 从本机私有巡检记录获取专用账号和已登记的 SSH 身份，以它们建立非交互 SSH。启用批处理并通过已知主机密钥确认目标，使用 `whoami`、`hostname` 和 `id` 核对账号与分组。需要管理员操作时使用原有通道，并按任务取得相应授权。
2. **AUTO** 变更前刷新主机基线，核对用户、双栈规则、Serve/Funnel、磁盘、Swap 和监听。同时验证 Xray 真实代理、x-ui 面板、Cloudflared 端到端入口、Tailnet 和 SSH，记录可比的验证方法及结果。
3. **AUTO** 核实 Hermes 官方支持的原生非 root 路径。需要 Compose 时，获批后按网络评估启动最小 Rootless 试点。逐项进行应用层复测并记录结果。
4. **LAB / LEARN** 专用账号可用后，练习一次回环服务的 SSH 隧道访问。后续在备份密钥保管方案获批后演示隔离恢复，以数据和权限通过校验为验收条件。
