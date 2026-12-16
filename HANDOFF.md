# 任务交接

## 当前上下文

截至 2026-12-16（北京时间），项目处于 Phase 1.2。用户在本机认证后，15:31 和 21:58 分别完成了 VPS 只读巡检。非交互 SSH 验证通过了主机校验，服务器拒绝了现有客户端公钥。VPS 未执行部署变更。已核实的事实与状态见 [PROGRESS.md](PROGRESS.md)。

| 位置 | 用途 |
| --- | --- |
| [PROGRESS.md](PROGRESS.md) | 已验证的时间、证据、阻塞和验收状态。 |
| [docs/docker-network-assessment.md](docs/docker-network-assessment.md) | Docker 网络风险、保护范围和试点回滚框架。 |
| [ROADMAP.md](ROADMAP.md) | 七阶段路线。 |
| [learning/01-ssh-tailscale-docker.md](learning/01-ssh-tailscale-docker.md) | 本阶段学习和实验。 |
| 操作电脑的私有临时目录 | 原始 SSH 巡检证据。通过当地会话核对退出码、结束标记和各检查段。归档时仅提取脱敏事实。 |

## 接手顺序

1. **APPROVAL** 为专用普通账号、公钥登记和受限权限提出最小变更集，事先确认备用控制台、配置备份、现有会话保留和回滚步骤。获批后验证第二条独立 SSH 连接的非交互登录及用户权限，再结束现有会话。
2. **AUTO** 变更前刷新主机基线，核对用户、双栈规则、Serve/Funnel、磁盘、Swap 和监听。同时验证 Xray 真实代理、x-ui 面板、Cloudflared 端到端入口、Tailnet 和 SSH，记录可比的验证方法及结果。
3. **AUTO** 核实 Hermes 官方支持的原生非 root 路径。需要 Compose 时，获批后按网络评估启动最小 Rootless 试点。逐项进行应用层复测并记录结果。
4. **LAB / LEARN** 专用账号可用后，练习一次回环服务的 SSH 隧道访问。后续在备份密钥保管方案获批后演示隔离恢复，以数据和权限通过校验为验收条件。
