# Docker 网络兼容性评估

主机基线来自 2026-12-16 21:58（北京时间）的 VPS 只读巡检。公网 TLS 证据来自同日较早的巡检。完整规则、地址和服务参数保留在本地。部署前重新采集基线。

| 组件 | 已观察到的事实和验证缺口 |
| --- | --- |
| 内核包过滤及 NAT | IPv4 和 IPv6 转发已开启，`iptables` 和 `ip6tables` 使用 `nf_tables`，当时两者的 `INPUT`、`FORWARD` 默认策略均为 `ACCEPT`。存在 Tailscale 的过滤、标记和源 NAT 规则。当时的主机规则未见 `DNAT` 或 `REDIRECT`。上游防火墙策略待独立核实。 |
| Xray / x-ui | Xray 和 x-ui 有监听套接字，x-ui 单元运行。已验证部分 Tailnet 端口的 TCP 连接。需要通过现有客户端验证实际代理流量，并通过用户授权的入口核对面板。 |
| Tailscale / Funnel | 服务端复核了两条公网 Funnel 映射，后端是 Xray 的回环监听。同日较早从公网中继验证了 TLS 握手。仍需验证代理端到端流量。 |
| Cloudflared | 进程有监听套接字，位于登录会话的 cgroup。未发现同名 systemd 单元。开机恢复机制和隧道端到端健康待核实。 |
| SSH / 管理入口 | Tailnet 的 SSH 服务和已知主机密钥通过验证。优先为新的管理账号建立单独的公钥认证和权限边界。 |

## 影响判断

**在生产代理主机上启用标准 rootful Docker bridge 属于高风险网络变更。** Docker 会管理 bridge 的过滤、NAT 和端口发布。根据守护进程的选项和启动时的系统状态，Docker 也可能改动转发设置和默认策略。Tailscale 和 Docker 的转发规则或状态过滤存在交互，影响取决于实际报文路径。`nf_tables` 是本机 `iptables` 命令使用的内核后端，Docker 选择 `nftables` 防火墙后端属于另一项配置。主机当前已启用双栈转发，最终风险仍要通过实际前后差异和链路探测验证。 [Docker 防火墙与转发](https://docs.docker.com/engine/network/packet-filtering-firewalls/) · [Docker nftables 后端](https://docs.docker.com/engine/network/firewall-nftables/) · [Tailscale 状态过滤](https://tailscale.com/docs/reference/messages/client/docker-stateful-filtering/)

现有 Funnel 使用本地回环后端，其风险重点是后端端口、进程、Tailscale 链路和资源竞争。Xray 与 x-ui 同时涉及实际代理或面板访问，TCP/TLS 成功只确认了对应传输层。Cloudflared 要继续验证已配置的真实业务入口，区分进程存在和隧道正常。容器发布端口还可能绕开原本预期的主机访问控制。 [Tailscale Funnel](https://tailscale.com/docs/features/tailscale-funnel) · [Docker 端口发布](https://docs.docker.com/engine/network/port-publishing/)

## 首次部署取舍

1. 重新核对 Hermes 官方支持的非 root 安装方式和持久化布局。若支持原生安装，优先使用专用用户和独立运行环境做 Hermes 单 Agent 验证，以减小此次网络变更面。
2. 需要 Compose 时，先在获批窗口试点 Rootless Docker。基线确认 cgroup v2 和非特权用户命名空间可用。试点仍需校验 `uidmap`、专用账号的 subordinate UID/GID、用户级 systemd 和实际资源限制。确认安装路径的服务启停行为，防止包安装启动系统级守护进程。 [Docker Rootless](https://docs.docker.com/engine/security/rootless/) · [Rootless 排障及限制](https://docs.docker.com/engine/security/rootless/troubleshoot/) · [Docker Debian 安装](https://docs.docker.com/engine/install/debian/)
3. Compose 首次试点只运行一个不发布端口的容器。需要管理 UI 时再在 `18000–18999` 中选经检查空闲的端口，绑定回环，通过 SSH 隧道验证，并从外部确认无意外公开暴露。生产负载权限和 Docker 管理权限分别控制。

## 变更窗口与回滚

- 变更前确认 VPS 控制台或等效恢复通道可用。将主机双栈规则、路由、转发值、Funnel 状态和监听摘要保存在受限的私有位置。记录拟安装包、单元、目录、端口和恢复步骤。
- 逐项对照 SSH、Tailnet、双 Funnel、Xray 真实代理、x-ui 面板、Cloudflared 真实入口及内存、Swap 和可用磁盘。记录安装前后差异，并复核公开监听。
- 出现现有功能退化、规则意外变化或显著资源压力时停止试点。优先停止新部署的单元或容器、撤销对应的新监听，并重新验证原服务。涉及主机策略恢复时，从恢复通道按变更差异复原获批项目，再复测链路。禁止以全局清空规则代替回滚。持久化状态保留到另行授权处置。
