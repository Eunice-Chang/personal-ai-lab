# 用一次 VPS 巡检理解 SSH、Tailscale 和 Docker

1. **它们是什么？** Tailscale 让设备通过私有网络互通。OpenSSH 在这条网络上验证服务器和用户身份，并建立远程终端。Docker 提供隔离的运行环境，Compose 描述容器如何一起启动、保存数据和连接网络。
2. **为什么需要它们？** Agent 可以在 VPS 上执行长任务。电脑通过 Tailscale 和 SSH 读取进度或管理运行状态。容器或专用用户环境让 Agent 的依赖、数据和更新更容易控制。
3. **它们位于哪一层？** Tailscale 属于设备互联，SSH 属于管理通道，Docker 或原生进程属于应用运行层。未来的 Hermes、DeepSeek Harness 和模型服务位于应用层。
4. **它们如何交互？** 本机先通过 Tailnet 到达 SSH 服务。SSH 客户端检查服务器主机密钥，然后服务器验证登录用户。对 Agent Web 界面可以让服务只监听 VPS 回环地址，再用 SSH 转发到本地。
5. **这次完成了什么？** 已有一轮成功的只读主机巡检，确认了运行服务、Funnel、转发规则和资源。后续非交互 SSH 尝试到达了正确的服务器，但现有客户端密钥未通过认证。证据的时间及验收进度见 [PROGRESS.md](../PROGRESS.md)。
6. **如何验证？** 先看目标是否在线，再查 TCP 端口、主机密钥和用户认证。登录成功后用 `id` 核对运行身份。应用检查分为监听、TCP/TLS 和实际请求，分别记录结果。
7. **常见故障如何排查？** 主机名解析失败时，从 Tailnet 状态识别正确目标。服务器拒绝公钥时，先确认使用了正确的登录用户、已有客户端身份和该用户登记的公钥。容器启动后网络异常时，检查安装前后路由、NAT、转发策略与端口绑定。 [Docker 包过滤](https://docs.docker.com/engine/network/packet-filtering-firewalls/) · [Tailscale Netfilter](https://tailscale.com/docs/reference/netfilter-modes)
8. **迁移时怎么做？** 在新主机建立管理身份并校验新主机密钥。通过部署档案重建进程和运行环境。再从独立的加密备份恢复 Agent 状态和工作区，并验证权限和业务链路。
9. **值得亲手做的 LAB。** 在本机或获批后的测试环境中新建一个只监听回环的临时服务。用 SSH 隧道在自己电脑访问它，再观察直接访问与隧道访问对应的监听地址。实验后停止临时服务。

## LAB · 验证专用账号

专用账号是 Linux 普通账号。管理员把公钥登记在这个账号的登录配置中。Windows 上的 SSH 客户端用本机私钥签名，VPS 用已登记的公钥验证。验证成功后，VPS 以专用账号的身份运行命令。

1. 在本机 PowerShell 用 `ssh-keygen -l -f` 查看公钥文件的指纹。`ED25519` 是密钥类型，`SHA256:` 开头的字段是公钥指纹。登记后对比两边的指纹即可核对是否使用了同一把公钥。
2. 进入已通过公钥认证的 SSH 终端。在终端分别运行 `whoami` 和 `hostname`。前者回答「我现在是哪个账号」，后者回答「命令在哪台电脑上运行」。
3. 输入 `exit` 退出 SSH，再执行一次 `hostname`。预先判断会显示哪台电脑的名字，然后用实际输出核对。

迁移 VPS 时，在新主机建立普通账号，核对新主机的 SSH 主机密钥，再登记客户端公钥并完成同样的独立登录验证。 [Debian OpenSSH 手册](https://manpages.debian.org/bookworm/openssh-server/sshd.8.en.html)
