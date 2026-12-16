# 部署进度

## 2026-12-16（北京时间）

**当前阶段** Phase 1.2。22:26 专用普通账号及非交互 SSH 通道通过验收。

### 已验证完成

| 时间 | 事项 | 验证依据 |
| --- | --- | --- |
| 15:31 | VPS 只读巡检 | 通过 Tailscale 和本机 OpenSSH 输入口令后，以 root 执行远程检查。核对了本机保存的输出、结束标记及 SSH 退出码 `0`。 |
| 15:31 | 用户、系统与工具 | 本地账户清单中只有 root 符合巡检的管理员或普通登录账号筛选条件。Debian 12、x86_64、4 vCPU、Python 3.11.2。Git、Node.js、Docker、containerd 和 `uidmap` 辅助命令未在 `PATH` 中发现。 |
| 15:31 | 存储与内存 | ext4 根盘可用约 35 GiB，内存总计 3.8 GiB，可用 3.1 GiB。约 255 MiB 的 Swap 文件已启用，当时未用。cgroup v2 和非特权用户命名空间可用。 |
| 15:31 | 防火墙、NAT 与转发 | 双栈 IP 转发开启。`iptables` / `ip6tables` 使用 `nf_tables`，当时 `INPUT` 和 `FORWARD` 默认策略均为 `ACCEPT`。核对了 nftables 以及 iptables 的过滤、标记、NAT 规则，存在 Tailscale 规则。 |
| 15:31 | 服务与端口 | SSH、Tailscale 和 x-ui 的 systemd 单元运行中，Xray 和 Cloudflared 有监听。两条 Funnel 映射指向 Xray 的回环监听，历史公网中继探测通过 TLS 握手。候选 AI 端口段在该快照的 TCP/UDP 监听中无冲突。 |
| 21:49 | 本地工具与 Tailnet | Windows Git、OpenSSH、Tailscale、WSL 和 `rg` 可用，WSL 注册了 Ubuntu。Windows Tailscale 正在运行，目标在线，经中继收到 Tailscale ping 回复，SSH 主机密钥校验通过。 |
| 21:58 | GitHub 公开仓库 | 用户创建 `personal-ai-lab` 后，核对了所有者、公开可见性和默认分支 `main`。未登录的 Git 查询可读取远端分支。 |
| 21:58 | 最新 SSH 与权限 | 用户在本机 OpenSSH 输入口令后，通过 Tailnet 以 root 执行第二轮只读巡检。已核对 SSH 退出码 `0`、脚本结束标记及各检查段。普通账号筛选仍为空，未发现足够的 subordinate UID/GID 分配。 |
| 21:58 | 最新资源与环境 | 可用内存 3.1 GiB、ext4 根盘可用 35 GiB，约 255 MiB 的 Swap 已启用、已配置为挂载项且当时未使用。Python 3.11.2 可用。Git、Node.js、npm、Docker、Compose 和 Restic 未在 `PATH` 中发现。 |
| 21:58 | 最新网络与服务 | IPv4 和 IPv6 转发开启。`iptables` / `ip6tables` 使用 `nf_tables`，`INPUT` 和 `FORWARD` 默认策略仍为 `ACCEPT`。存在 Tailscale 的过滤、标记和源 NAT，本次未发现主机 `DNAT` 或 `REDIRECT`。SSH、Tailscale、x-ui 的单元运行，Xray 和 Cloudflared 有监听，两条现有 Funnel 路径仍配置到回环。`18000–18999` 无 TCP/UDP 监听。 |
| 21:58 | Cloudflared 进程归属 | 进程位于一个登录会话的 cgroup，未发现同名 systemd 单元。开机恢复机制和隧道端到端健康待核实。 |
| 22:20 | 专用账号变更及回退 | 用户批准后，通过现有管理员 SSH 通道备份账户配置，创建普通 UID 和同名组。首次脚本误读 sudo 的退出码并回退，新账号已设为过期，未登记公钥。 |
| 22:22 | sudo 权限复核及第二次回退 | 管理员查询确认新账号没有 sudo 权限，且首次回退已使账号过期。第二次尝试在解析 SSH 授权文件路径时因脚本错误中止。账号已再次设为过期，公钥尚未登记。 |
| 22:26 | 专用普通账号及公钥认证 | 已确认专用账号无 sudo 授权，属于自己的组，密码字段锁定。登记的 ED25519 公钥指纹与本机一致。另起 SSH 连接并禁用密码认证，验证实际账号及远端主机，退出码 `0`。原有管理员通道及其 SSH 有效配置通过复核。 |
| 22:26 后 | 现有网络服务回归 | SSH、Tailscale 和 x-ui 单元处于运行状态，Xray 和 Cloudflared 进程仍运行。复测历史基线中的三个 Tailnet TCP 端口均可达，Serve/Funnel 映射与 21:58 快照一致。Xray 和 Cloudflared 的应用端到端验收待做。 |
| 22:38 | Hermes 安装前检查 | 通过普通账号的非交互 SSH 完成。VPS 可访问 Hermes 官方安装入口和官方 GitHub 仓库，可用内存约 3.0 GiB，根盘可用约 35 GiB。`git`、`xz-utils` 和 `libatomic1` 尚未安装。按当前 APT 索引模拟安装这三项及必要依赖，结果为新增 11 个包，0 个升级，0 个移除。 |

### 失败、执行中和待人工授权

| 状态 | 事项 | 验证依据或阻塞 |
| --- | --- | --- |
| 待人工授权 | 后续 Phase 1 服务器变更 | 持久化目录、软件和 Swap 变更尚待各自安排与批准。标准 Rootful Docker 安装会涉及潜在主机网络变更。 |
| 待人工授权 | Hermes 最小部署 | 首次部署计划使用官方用户级 CLI 路径和独立运行时，初始范围为安装与本地 CLI 验证。模型调用和后台网关单独验收。 [Hermes 安装文档](https://hermesagent.com/docs/getting-started/installation) |
| 计划 | Hermes、DSH、OpenCode Go、微信和备份 | 均未部署或完成验收。Meta-Harness 待两个 Agent 各自稳定后再评估。 |

### 技术决策、风险与下一步

- 已具备普通用户的非交互 SSH 通道。首次 Agent 部署优先核实官方支持的原生非 root 路径。需要 Compose 时再试点 Rootless Docker。该选择属于待验证的部署方案。 [Docker 网络评估](docs/docker-network-assessment.md)
- 两条现用 Funnel、Xray、x-ui、Tailscale、SSH 和 Cloudflared 都进入回归范围。现有证据只覆盖部分 TCP/TLS 链路。Cloudflared 的开机恢复和端到端健康、实际代理流量、上游防火墙与 IPv6 公网可达性仍需核对。
- 日报可使用公开仓库默认分支中的本文件作为进度来源。服务器变更前重新核对资源和端口，准备回滚步骤与恢复通道。 [交接](HANDOFF.md)
