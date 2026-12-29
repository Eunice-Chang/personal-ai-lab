# 部署进度

## 2026-12-29（北京时间）

**20:29–20:32 · 微信文件与编程升级** 普通账号独立构建 DevLab 候选环境，保留原包和旧镜像，空闲时切换。合成数据验证中文 DOCX、XLSX 跨轮读写、文字 PDF 提取、Python 三项断言及 C++17 编译运行。隔离附件缓存内 CSV 汇总得 42，生成 Word 和 Excel，均可暂存并通过权限检查。上线后复核依赖与 Hermes 技能列表。尚未在手机验证新技能调用及收件，不含扫描件 OCR。SSH、Tailscale、x-ui、Gateway 活跃，Xray 进程存在，TCP 监听数前后均为 12。Cloudflared 仍未检出。

**20:25–20:27 · 微信文件处理专项（服务端）** 按工具调用 ID 去重。真实会话中附件导入 3 次，1 次错误、2 次成功（各 22 字节）。最后一次导入后 DevLab 的 CSV 汇总命令退出码 0 且保存成功，回传工具暂存 9 字节结果，最终回复包含完全匹配的独立附件标记。无手机收件证据。此链路与 coding_workspace 的 Python 写入执行分开验收。

- 已部署的微信文件桥接模块 6 项隔离测试全部通过，覆盖二进制往返、原生路径、无效导入导出、Python 汇总合成 CSV 得到 42、拒绝指定收件人或宿主目录。未向微信另发消息。
- 测试前后 Gateway、SSH、Tailscale、x-ui 活跃，Xray 进程存在，两项 Funnel 启用。Cloudflared 仍未检出进程，系统和用户同名单元均未找到。未改动代理。候选端口空闲，根盘可用 31 GiB，候选 DSH 账号未发现。生产备份和独立部署等待存储、口令托管及管理员授权。

**Phase 2 · AUTO / LAB · 19:48–19:50** 仅复核运行状态和既有记录，未触发模型任务、重发通知或更改服务。

- 云端 SSH 经指定私网代理和双端密钥校验成功。非 root 专用账号只属于同名组，Docker 管理套接字不可写。非交互 sudo 权限查询要求密码，未取得完整授权列表。
- **排队通过（服务端）** 微信 92 条独立平台消息对应 92 条 queue 终态记录，无有效租约。按同会话平台消息标识关联入站和消息表，取各消息后首条非空 stop 回复。12 月 27 日 13:01 的连续两条中，第二条在第一轮开始后、首条回复完成前约 18 秒入站，首条完成约 2.94 秒后第二轮用户记录落库，两次回复完成相隔约 13.63 秒。未推断手机显示时间。
- **定时通知通过（服务端）** 两个独立任务均 completed / delivered。**微信编程待证**，有 DevLab 操作记录，但未发现 write_text 或 run_python 调用，原工作区仅有 1 个 Python 文件。既有 CLI 和沙箱验收不重跑。
- Gateway 运行中，微信 connected，通用终端及原生文件工具禁用。SSH、Tailscale、x-ui 单元 active，Xray 进程存在，两项 Funnel 启用。仍未发现 Cloudflared 进程，应用链路未验。可用内存 2696 MiB、根盘可用 31 GiB、Swap 未用，候选端口 18080 无 TCP 监听。
- **生产备份预检** 原生完整备份支持 --routines-paused 与 --keep 0，拟在独立私有目录暂停归档内任务并保留旧档。外置编程目录单独纳入，DevLab 目录约 429 MiB，须区分用户数据与可重建依赖。等待独立目的地和可恢复口令托管确认，未生成生产归档。未查到候选 DSH 账号，独立部署等待备份和账号授权。

## 2026-12-27（北京时间）

**Phase 2 · AUTO / LAB** 02:58–02:59 经云端 Tailnet 代理多次使用普通账号登录，专用身份和固定主机密钥匹配，临时文件已清理。

- Gateway 已启用且运行中，重启计数 0，Linger 开启，微信 connected，活动 Agent 和未过期会话租约均为 0。微信入口启用网页、公开 GitHub 与编程工作区，通用终端、原生文件工具关闭。
- VPS 编程工作区 9 项测试全部通过。微信入站账本 72 条 queue 均为 terminal，未发现微信编程工具结果。仍需手机连续两条消息验证真实写入、执行和忙时排序。
- 可用内存约 2.6 GiB，根盘可用 31 GiB，Swap 未用。候选端口 18080 未监听。SSH、Tailscale、x-ui 单元 active，Xray 进程存在，Funnel 配置有两项启用。未验证代理应用端到端。
- **异常 / APPROVAL** 主机近期重启，Cloudflared 可执行文件存在，但未检出进程或同名系统服务，用户服务不活跃。待核实隧道用途及原启动方式。未变更网络、权限或服务配置。

## 2026-12-25（北京时间）

**当前阶段** Phase 2 · 微信公开网页查询真实入站和定时投递已复核，编程工作区服务器复测通过。手机端编程与忙时两条消息的顺序专项待验收。加密备份合成恢复演练及 Phase 3 部署预检完成。

| 时间 | 状态 | 事项和证据 |
| --- | --- | --- |
| 10:13–10:14 | 已验证 | 经批准的备用 SSH 连接普通账号，Gateway `active/running`、微信 `connected`、重启计数 1、Linger `yes`。AI 候选端口段无监听，Gateway 单 TCP 监听在回环。SSH、Tailscale、x-ui 单元与 Xray、Cloudflared 进程正常，Serve/Funnel 映射与基线一致。可用内存 2491 MiB、磁盘 32 GiB、Swap 未用。 |
| 10:14–10:17 | 已验收 · 微信网页 | 只读核对自 12 月 24 日网页工具部署以来的真实 Weixin 会话，记录 16 次 `web_search` 与 25 次 `web_extract` 工具结果。其中 33 条结果包含来源 URL，多次任务具有实际最终回复。公开档案仅记录数量与脱敏验证事实。 |
| 10:14–10:17 | 部分验收 · 排队 | 配置仍为 `queue`。两份近期微信会话的 admission 账本累计 59 条 `queue` 意图，均为 `terminal` 终态，复核时无活动 turn lease。忙碌时第二条消息等待第一条的专门端到端实验尚待用户手机验证。 |
| 10:14–10:17 | 已验收（服务器） · 编程 | VPS 9 项自动测试再次全部通过，实际沙箱验证宿主用户目录不可见、工作区只读、进程创建拒绝、网络隔离及资源限制。编程工作区现有 1 个 Python 文件，为前次 CLI 创建的测试项目；直接通过同一沙箱复跑，退出码 0、三项断言验收标记一致、无超时。微信会话此时未发现编程 MCP 工具结果，因此手机编程待验证，已发出小任务测试请求。 |
| 10:14–10:17 | 已复核 · 定时通知 | 2 项一次性 Cron 任务均已完成 1/1 且自动禁用。两条独立执行账本记录均为 `completed / delivered`，无其他启用任务。证据覆盖服务端投递。 |
| 10:17–10:18 | 已验收（合成数据） · 加密恢复 | 使用 Debian 索引校验的 Restic 0.14.0 用户级解包运行，合成 SQLite 在线快照与文本进入加密仓库；错误口令拒绝，`check --read-data` 成功，独立目录恢复 2 个文件的 SHA-256 匹配，SQLite 完整性及测试值通过。未使用真实会话、凭证或项目数据。生产备份待确定独立存储位置和口令托管。 [方案](docs/backup-recovery-plan.md) |
| 10:17–10:18 | 已预检 · Phase 3 | 当前 VPS 未装 Node.js/npm。npm registry 返回官方 DSH 包 `0.3.0-rc.4` 及 Node 引擎条件；官方 Node 发布索引确认 v24.24.0 LTS Linux x64 可用。VPS 对两官方目录均 HTTP 200，候选 18080 端口无监听。已核对官方 Web、headless、ACP 和自定义模型配置。DSH 尚未安装，独立账号与模型凭证待部署阶段相应授权。 [部署方案](agents/deepseek-harness/DEPLOYMENT.md) |

**下一步** 手机编程及连续消息专项完成后复核实际工具调用和排序；确定私有异地备份目的地及口令保管，按方案创建生产加密快照并隔离恢复。之后进入独立 DSH 安装和真实模型调用验收。本轮未变更 Gateway 配置、主机网络或管理员权限，SSH 备用通道两次短暂超时后成功恢复检查。

## 2026-12-24（北京时间）

**当前阶段** Phase 2 · Hermes 专项测试已通过。微信任务入口已接入公开网页查询、自动排队、一次性模型任务回传及隔离编程工作区。手机端网页、忙时排队及编程任务仍待实测。

| 时间 | 状态 | 事项及实际验证依据 |
| --- | --- | --- |
| 10:14–10:17 | 已验证完成 | 经此前获批的公网 SSH 备用通道和主机密钥校验，以专用普通账号连接。VPS 部署前可用内存 2525 MiB、磁盘 32 GiB、Swap 未使用；Gateway 正常运行，活动 Agent 为 0，微信已连接。既有网络服务存活、Serve/Funnel 配置与已验证基线一致。 |
| 10:17 | 已验证完成 | Home Channel 在 Hermes 配置与平台环境变量中均已设置且一致，目标与近期受授权微信私聊及唯一允许账号匹配；群聊关闭。微信工具集仍仅为 GitHub 公开只读 MCP。 |
| 10:18–10:20 | 已验收 · Memory | 原生记忆及用户画像文件最初均不存在。CLI 通过 `memory` 工具成功写入一条真实项目访问规则，持久记忆文件出现该规则。独立新会话的用户输入未包含规则标识，工具调用为 0，仍准确回忆出规则及限制。两个会话 ID 不同，数据库有系统提示哈希但未保存提示正文，因此以文件、实际写入事件和跨会话回忆作为验收证据。仅新增项目记忆，用户画像文件仍未创建。 |
| 10:20–10:21 | 已验收 · Skills | 新增 [项目状态摘要 Skill](skills/personal-ai-lab-status-summary/SKILL.md)，部署源文件并核对 SHA-256 哈希。CLI 实际调用 `skill_view` 1 次，返回 Skill 内容，完整匹配规定的四行格式，`skill_manage` 调用 0 次。 |
| 10:21–10:24 | 已验收 · Cron（脚本模式） | 通过 Hermes CLI 建立一次性测试任务，计划时间 10:23:01，执行器在 10:23:55 认领并于 10:24:06 完成。内部脚本产生验收标记，输出文件存在，执行账本为 `completed`、投递结果为 `delivered`，目标通过 Home Channel 解析到授权微信私聊。重复计数 1/1，完成后自动禁用，无下一次运行时间、无投递错误或未核实状态。没有启动模型会话，模型用量为 0。此证据覆盖脚本型定时任务与服务端投递，手机阅读状态和模型型定时任务另行验证。 |
| 10:24–10:25 | 已验收 · SubAgent | CLI 实际执行 `delegate_task` 1 次，创建一个独立子会话，子 Agent 仅进行 1 次模型调用、无工具调用，返回正确算术结果。子任务状态与退出原因均为 `completed`，无截断，父 Agent 原样返回正确结果。数据库存在独立父子会话及对应的用量记录。 |
| 10:25–10:26 | 已验证完成 | 验收后未发生 Gateway 重启，用户级服务为 `enabled`、`active/running`，Linger `yes`、微信 `connected`、活动 Agent 为 0；无启用的测试定时任务。实际 `hermes tools list --platform weixin` 验证 Memory、Skills、Cron、SubAgent、终端等内置和插件工具均禁用，唯一 MCP 服务为 `github_public`。Gateway 单个 TCP 监听在回环，AI 候选端口段无监听。SSH、Tailscale、x-ui 单元与 Xray、Cloudflared 进程正常，Serve/Funnel 与基线一致。可用内存 2487 MiB、磁盘 32 GiB、Swap 未使用。 |

### 模型用量与实测资源

模型均为现有 `opencode-go` / `deepseek-v4.1-flash`。输入 tokens 使用 CLI 汇总口径（含缓存读），会话数据库分别核对非缓存输入与缓存读。资源采用约 1 秒间隔的系统可用内存及 Gateway cgroup 内存采样；最小值和峰值是对应测试窗口内观测值。

| 测试 | API 调用 | 输入 tokens | 输出 tokens | 其中缓存读 | 耗时 | VPS 最低可用内存 | Gateway 内存峰值 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Memory 写入 | 2 | 5809 | 98 | 3328 | 15.1 s | 2397 MiB | 583 MiB |
| Memory 新会话回忆 | 1 | 2874 | 22 | 0 | 10.1 s | 2408 MiB | 578 MiB |
| Skills | 2 | 8700 | 89 | 4608 | 13.5 s | 2407 MiB | 572 MiB |
| Cron（创建至完成） | 0 | 0 | 0 | 0 | 134.2 s | 2393 MiB | 572 MiB |
| SubAgent 父会话 | 2 | 6069 | 136 | 3584 | 15.8 s | 2401 MiB | 572 MiB |
| SubAgent 子会话（含在父任务耗时内） | 1 | 760 | 10 | 0 | 1.92 s | 同上 | 同上 |
| 合计 | 8 | 24212 | 355 | 11520 | — | 2393 MiB | 583 MiB |

### 决策、风险与下一步

- Memory 只留下真实的公开项目访问规则，未创建用户画像。原生记忆、测试证据和定时任务运行数据留在专用用户私有目录中；Hermes 与 Memory 父目录权限均为 `0700`。公开仓库仅增加 Skill 源文件及脱敏验收摘要。
- 四项专项测试按顺序执行，SubAgent 只启动一个子任务；所有新增模型调用都是小规模任务。Cron 使用原生一次性脚本型任务，平台账本已确认投递，完成后无活动 Cron 项。持续任务和模型型 Cron 的专门权限及用量另行验证。
- 微信仍保持此前只读查询工具范围，本轮未扩大微信工具权限，未重启 Gateway、未修改主机网络及系统权限。既有代理应用端到端链路、开机恢复及加密备份恢复仍待安排。
- Hermes 核心使用能力专项验收完成。后续进入 Phase 3 前准备备份恢复及独立 DSH 部署方案，按当前官方文档和 VPS 资源重新验证。学习与实验见 [Hermes Memory、Skills、Cron 与 SubAgent](learning/04-hermes-memory-skills-cron-subagent.md)。

### 午后追加 · 微信常驻任务入口

| 时间 | 状态 | 实际结果 |
| --- | --- | --- |
| 13:47–13:48 | 已验证 | 备用 SSH、用户级 Gateway、微信连接与代理基线正常。Gateway 已配置 `Restart=always`、5 秒重启间隔和 Linger，变更前可用内存 2517 MiB，Swap 未使用。 |
| 13:48–13:50 | 已验证（CLI） | 使用现有模型，在只启用网页工具的会话中分别真实调用 `web_search`、`web_extract` 各 1 次，均收到 Debian 官方资料，最终回复附官方来源。耗时 16.5 秒。现有安装的网页提取代码包含出站地址校验。 |
| 13:49–13:50 | 已部署 | 备份用户配置，微信平台启用内置 `web`，保留 `mcp-github_public`。解析实际工具集验证此时唯一启用的内置工具集是 `web`，其他工具集及微信白名单未变。此项修改未重启 Gateway。 |
| 13:51–13:54 | 已验收 · 模型型 Cron | 使用受限 CLI 工具创建一次性模型任务。执行前确认 `enabled_toolsets=[]`，任务无脚本，只投递已授权的微信 Home Channel。13:53:54 认领，13:54:08 完成；账本从 `queued` 更新到 `delivered`，实际模型回复与验收标记完全一致，调用工具 0 次。任务完成 1/1，已自动禁用。服务端已确认投递，未确认手机端已读。 |
| 13:55–13:57 | 已启用 · 自动排队 | 用户批准在空闲时重启。使用 Gateway 实时工作查询确认无活动任务，备份配置，仅将 `display.busy_input_mode` 改为 `queue`，通过官方 CLI 进行受保护的重启。新进程已运行且微信重新连接。两条连续微信消息的排队顺序尚待手机端实测。 |
| 13:57–13:58 | 已验证 | Gateway `active/running`、`enabled`，重启计数 1，对应本轮获批操作。单个 TCP 监听仍仅在回环，AI 候选端口段无监听。SSH、Tailscale、x-ui 单元正常，Xray、Cloudflared 进程存在，Serve/Funnel 映射与基线一致。可用内存 2651 MiB、磁盘 32 GiB、Swap 未使用。 |
| 14:00–14:01 | 已验证（隔离原型） | 用户级 transient systemd 路线因用户 D-Bus 不可用而中止。改用经 Debian 索引 SHA-256 验证且只解包到普通账号私有目录的 Bubblewrap，测试进程可读写指定工作区，宿主用户目录未挂载，`/usr` 只读，无外网路由，未传入模型凭证。工具尚未接入微信，仍需验证执行资源限制和附件交付。 |

| 本轮测试 | 模型 API 调用 | 输入 tokens（含缓存读） | 输出 tokens | 缓存读 | VPS 最低可用内存 | Gateway 内存峰值 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 网页搜索与抓取 | 2 | 8200 | 314 | 3840 | 2394 MiB | 573 MiB |
| 创建一次性模型任务 | 3 | 12892 | 239 | 8704 | 2406 MiB | 573 MiB |
| 调度执行及投递 | 1 | 1026 | 45 | 256 | 2395 MiB | 582 MiB |

下一步先核对手机直接发起的网页查询和两条连续消息的排队顺序。官方 GitHub MCP、图像和语音按批次配置，按需取得权限和凭证。长任务恢复和 VPS 开机恢复仍待演练。完整执行与验收顺序见 [微信任务工作流](docs/wechat-task-workflow.md)。

### 晚间追加 · 隔离编程工作区

| 时间 | 状态 | 实际结果 |
| --- | --- | --- |
| 19:18–19:20 | 已验证 | 部署 [编程工作区 MCP](integrations/mcp/coding-workspace.md) 源文件且哈希一致。首次实际沙箱测试发现 Bubblewrap 需要显式创建用户命名空间，补齐参数后 VPS 上 9 项自动测试全部通过，包括实际 Python 执行、路径越界、符号链接、覆盖规则、无外网路由、宿主用户目录不可见、工作区只读、进程创建被拒绝，以及 CPU、地址空间和临时存储限制。Windows 本地的通用测试通过，Linux 专项由 VPS 实测。 |
| 19:20–19:23 | 已验收（CLI） | 备份 Hermes 配置并注册新 MCP。首次 CLI 真实请求发生于工具尚未完成发现时，调用工具 0 次并如实返回无法执行。直接 stdio 握手及 `hermes mcp test coding_workspace` 均发现 4 个工具。在新会话重试并真实调用 `write_text` 和 `run_python` 各 1 次，保存 Python 项目，实际运行 3 项断言，退出码 0，标准输出与预期验收标记一致。 |
| 19:23 | 已部署 | 确认 Gateway 实时空闲，备份配置后将 `mcp-coding_workspace` 加入 Weixin。实际工具列表仅启用 `web` 和两个受限 MCP 服务，网关 PID 未变。通用终端和原生文件工具仍未开放；自动排队配置保持 `queue`。 |
| 19:24 | 已验证 / 待手机确认 | Gateway 与微信仍连接正常，重启计数保持 1。单个 TCP 监听仅位于回环，候选 AI 端口段仍无监听。SSH、Tailscale、x-ui 单元及 Xray、Cloudflared 进程正常，Serve/Funnel 映射基线一致；可用内存 2522 MiB，磁盘 32 GiB，Swap 未使用。已向用户发送手机端编程任务验收请求，实际入站/执行待验证。 |

CLI 首次未发现工具的请求使用 1 次 API、838 tokens。成功重试使用 DeepSeek V4.1 Flash / OpenCode Go，4 次 API、输入 13316（含缓存读 9984）、输出 371，共 13687 tokens，耗时 18.8 秒；VPS 最低可用内存 2377 MiB，Gateway 峰值 590 MiB。两次共 14525 tokens。编程文件持久化到普通用户的独立私有工作区，运行时只读挂载，外网与宿主用户目录隔离。下一步完成微信实际编程验收，并扩展附件/PDF、结果文件回传和更复杂的开发环境。

## 2026-12-23（北京时间）

**当前阶段** Phase 2 · 微信 GitHub 只读查询专项验收已通过。备用 SSH、VPS 工具部署、Hermes 真实结构化调用、微信手机端到端查询及服务回归均已验证。

| 时间 | 状态 | 事项及验证依据 |
| --- | --- | --- |
| 15:21–15:27 | 阻塞 | 本机 Tailscale 服务存在，但客户端处于 `NoState`，目标未出现在在线节点清单中。已有主机密钥校验的 SSH 尝试退出码 `255`。已通知用户恢复 Tailnet 登录。本次没有取得 VPS 新快照，也未修改服务器。 |
| 15:26 | 已验证完成（本地） | [GitHub 公开仓库只读 MCP 工具](integrations/mcp/README.md) 完成，Python 标准库实现。4 项本地自动测试通过，覆盖 MCP stdio 握手、单个只读工具、固定 HTTPS 请求、结果范围与错误处理。 |
| 15:26–15:27 | 已验证完成（本地） | 首次直接请求 GitHub API 返回 HTTP 403，工具按预期返回错误；另行确认 API 可达后重新人工验证，真实主题查询返回 3 项公开仓库及 Star 数与 GitHub 链接。 |
| 15:31 后 | 已确认连接故障 | Windows Tailscale 服务运行中，客户端无法同步协调服务器。经只读网络诊断，直接访问官方机器接口时返回 URL 过滤 HTML 页面，无法解析成 Tailscale 所需数据，DERP 映射获取也失败。本机已有代理的测试响应不稳定。用户当前无法切换网络，并选择暂不修改服务配置。 |
| 15:50 | 已验证完成 | 用户授权尝试公网 SSH。当前网络中的公网 IPv4 直连被重置，已有本机代理通过 HTTP CONNECT 建立公网 SSH 通道。使用此前已登记的公钥身份及固定主机密钥校验，确认目标主机和专用普通账号，SSH 退出码 `0`。 |
| 15:50–15:53 | 已验证完成 | 部署前基线：约 2.5 GiB 可用内存、32 GiB 可用磁盘、Swap 未使用；Gateway 运行、微信已连接、活动 Agent 为 0。SSH、Tailscale、x-ui 单元正常，Xray 和 Cloudflared 进程存在，AI 候选端口段无监听。最初按精确进程名查询漏计 Xray，经进程名复核确认实际存在。 |
| 15:53 | 已验证完成 | 将只读 GitHub MCP 脚本部署到专用用户目录，文件哈希与本地一致。用 VPS 系统 Python 通过 MCP stdio 握手，并进行真实 GitHub 查询，返回 3 项公开仓库。 |
| 15:54 | 已验证完成 | 备份 Hermes 私有用户配置并比对内容，备份及配置权限 `0600`。用官方 CLI 增加 `github_public` MCP 服务及微信的 `mcp-github_public` 工具集，独立读取复核通过。Gateway 未重启。 |
| 15:54–15:55 | 已验证完成 | Hermes CLI 使用现有 `opencode-go` 和 `deepseek-v4.1-flash` 进行实际查询，退出码 `0`。事件流包含 `tool_search`、`tool_describe` 和 `mcp__github_public__search_public_repositories` 共 3 次结构化调用及 3 次成功结果。最终答复的 3 个 GitHub 链接来自真实工具响应，未出现 DSML 标记。Hermes 报告输入 12613、输出 342、合计 12955 tokens，其中缓存读 9472。 |
| 15:55 | 已验证完成 | Gateway 保持同一进程、`active/running`、微信 `connected`，重启计数 0。SSH、Tailscale、x-ui 单元及 Xray、Cloudflared 进程通过回归，Serve/Funnel 映射哈希与本轮基线一致，AI 候选端口段未新增监听。可用内存约 2.5 GiB。 |
| 15:57 | 已验证完成 | `hermes tools list --platform weixin` 复核所有内置和插件工具集均禁用，MCP 服务 `github_public` 启用。 |
| 16:03（16:25–16:27 复核） | 已验收 | 用户在微信发出真实仓库查询并确认收到正常推荐。服务器 Weixin 会话记录的入站时间为 16:03:01，最终回复为 16:03:17。使用 `opencode-go` 和 `deepseek-v4.1-flash`，共 4 次结构化调用，分别为 1 次工具描述和 3 次 GitHub MCP 搜索，均有对应工具结果，3 次搜索的调用及返回 ID 完全匹配。真实 GitHub REST API 查询共返回 30 个不同的公开仓库。最终回复中的 3 个 GitHub 链接及其 Star 数均与工具结果精确一致，结束原因 `stop`，无原始 DSML 标记。此会话记录 3 次模型 API 请求、输入 7007、输出 834 tokens，缓存读 6144。 |
| 16:27 | 已验证完成 | 验收后 Gateway 仍为 `enabled`、`active/running`，Weixin `connected`、Linger `yes`，重启计数 0、活动 Agent 为 0。Gateway 单个 TCP 监听位于回环，AI 候选端口段仍无监听，配置权限 `0600`。SSH、Tailscale、x-ui 单元正常，Xray 和 Cloudflared 进程存在，Serve/Funnel 映射与本轮基线一致。可用内存约 2.5 GiB、磁盘 32 GiB、Swap 未使用。 |

**验收结论与下一步** 微信 GitHub 公开仓库搜索任务从手机入站、实际外部工具执行到结果回复均通过验收。现有本机代理提供临时公网 SSH 备用通道，仍需网络连通性。本次验收仅执行只读检查。微信工具能力限于公开 GitHub 搜索，其他任务能力按实际需求独立验证。后续安排 Hermes Memory、Skills、定时任务、SubAgent 的小规模测试；主动消息投递前核对 Home Channel，原有代理服务的完整应用链路和开机恢复仍待验收。MCP 的 `connect_timeout` 已弃用，当前配置有效，后续配置更新时采用内部默认连接超时。 [接入与验收](integrations/mcp/README.md)

## 2026-12-22（北京时间）

**当前阶段** Phase 2 · Hermes CLI、OpenCode Go 模型调用、后台 Gateway 和个人微信双向问答均已通过验收。Home Channel、Hermes 能力专项测试、备份恢复和后续 Agent 待部署或验证。

### 已验证完成

| 时间 | 事项 | 验证依据 |
| --- | --- | --- |
| 15:47–15:48 | 部署前基线 | 专用普通账号非交互 SSH 正常。Hermes `v1.0.5`。可用内存约 3.0 GiB、磁盘约 32 GiB，候选 AI 端口范围没有监听。现有网络服务通过存活检查。 |
| 15:48–15:49 | OpenCode Go 凭证配置 | 用户在私有 SSH 窗口完成录入。认证模型目录返回有效数据后保存至 Hermes 的受限凭证文件，文件权限 `0600`。当前公共目录及 Hermes 内置入口均返回 HTTP 200、40 项。 |
| 15:50 | 首次测试参数修正 | CLI 会话创建时拒绝当前版本不支持的推理参数 `off`。通过日志定位，修正为所支持的 `none`，首次请求在会话创建阶段中止。 |
| 15:53 | 真实模型调用 | Hermes CLI 使用 `opencode-go` 和 `deepseek-v4.1-flash` 进行限轮次测试。实际响应为 `LAB_OK`，退出码 `0`，工具调用 0 次。Hermes 报告输入 603、输出 3、合计 606 tokens，耗时约 22.4 秒。 |
| 15:54 | 默认模型持久化 | 备份 Hermes 用户配置，通过 `hermes config set` 保存提供商 `opencode-go` 和默认模型 `deepseek-v4.1-flash`。用独立 `config get` 读取并确认两项值。配置文件与凭证文件均为 `0600`。 |
| 15:54–15:56 | 安装范围与服务回归 | SSH、Tailscale、x-ui 单元及 Xray、Cloudflared 进程通过检查，三个基线 Tailnet TCP 端口可达，Serve/Funnel 映射与既往基线一致，候选 AI 端口范围没有新增监听。单次 CLI 调用自动启动了一个临时 Gateway 进程，验证其身份和无活动本地连接、无启用定时任务后将其停止；终态确认无 Gateway 进程，未设置持久服务。可用内存恢复约 3.0 GiB。 |
| 16:23 | 用户级 Gateway 常驻前提 | 用户明确批准启用 systemd Linger。普通账号自行启用时系统拒绝，通过现有管理员 SSH 通道完成 `loginctl enable-linger`，核对原值和新值 `yes`。 |
| 16:25 | 个人微信认证与权限 | 使用已安装的 Nous Research 官方 Weixin 插件 `v2.0.3`，用户在私有 SSH 窗口完成腾讯 iLink 二维码授权。验证受限凭证保存，唯一允许的私聊账号与扫码返回身份一致，群聊关闭。初始消息入口限定为纯对话，已通过实际工具列表解析确认工具数为 0。 |
| 16:27 | 后台 Gateway | 通过官方安装命令创建用户级 systemd 服务，确认 `enabled`、`active/running`，运行 UID 为专用普通账号，Linger 为 `yes`。Gateway 状态为 `running`，Weixin 平台状态为 `connected`。没有重启服务器，实际重启恢复待演练。 |
| 16:29 | 常驻后的资源及网络回归 | 用户级 Gateway 在独立 SSH 检查中保持运行，重启计数 0，服务占用约 410 MiB 内存。可用内存约 2.6 GiB，可用磁盘约 32 GiB。Gateway 的监听仅在回环；候选 AI 端口段没有新增监听，Serve/Funnel 与变更前一致，原有服务存活及三个基线 Tailnet TCP 端口均通过复测。 |
| 16:35 | 个人微信双向问答 | 用户在微信发送指定测试消息并明确确认收到 `WX_LAB_OK`。服务器在 Weixin 会话中核对到入站和机器人回复，回复时间 16:35:26，模型 `deepseek-v4.1-flash`、提供商 `opencode-go`，1 次 API 调用，工具调用 0 次。Hermes 报告输入 535、输出 7 tokens。手机端确认与服务器会话记录一致。 |
| 16:38 | 微信验收后的回归 | 用户级 Gateway 保持 `enabled`、`active/running`，Weixin 为 `connected`，Linger 为 `yes`，重启计数 0，监听仍仅在回环。原有 SSH、Tailscale、x-ui、Xray、Cloudflared 存活及三个基线 Tailnet TCP 端口可达，Serve/Funnel 与变更前一致。此时约有 2.5 GiB 可用内存及 32 GiB 可用磁盘。 |
| 17:41 | 微信工具调用异常的只读复核 | 从相关 Weixin 会话记录确认，DeepSeek 回复包含原始 DSML 工具调用标记，助手结束原因为 `stop`，结构化工具调用、终端执行结果和工具角色消息均为 0。当前微信入口为纯对话模式。没有发生实际工具执行，工具调用能力及模型输出兼容性需要单独验收。 [DeepSeek V4.1 工具调用编码](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/encoding/README.md) |

### 尚未完成

| 状态 | 事项 | 后续验收 |
| --- | --- | --- |
| 待配置 | 微信 Home Channel | 普通问答已通过验收。Home Channel 是后续定时任务和主动消息的默认收件会话，本轮检查时尚未设置。用户可以在已授权的私聊中发 `/sethome` 进行配置，再核对目标归属。 [Hermes 微信指南](https://hermesagent.com/docs/user-guide/messaging/weixin) · [定时任务文档](https://hermesagent.com/docs/user-guide/features/cron) |
| 待专项验收 | 微信只读工具与输出兼容性 | 先明确只读查询工具和准入范围，再用小规模外部查询验证模型发出的结构化调用、实际工具结果及正常自然语言回复。现有微信工具权限维持初始配置。 |
| 计划 | Gateway 开机恢复与私有管理入口 | 已启用用户级服务和 Linger。实际重启恢复及其他管理界面的接入仍待安排。 |
| 计划 | Hermes Memory、Skills、定时和 SubAgent | 分别做小规模实测，依据模型用量和 VPS 资源决定后续设置。 |
| 计划 / 待人工授权 | 基础设施、备份与恢复 | 建立持久化和加密异地备份的恢复方案。此前 Phase 1 的 Swap、Docker 及备份恢复仍待安排。 |
| 计划 | DSH 和跨 Agent 协作 | 继续按照 [ROADMAP.md](ROADMAP.md) 执行。 |

### 技术决策与下一步

- 已采用 Hermes 原生 `opencode-go` 提供商，并以验证通过的模型作为默认选择。后续用受控任务验证工具调用、记忆和后台运行。 [Hermes 提供商文档](https://hermesagent.com/docs/integrations/providers) · [OpenCode Hermes 接入文档](https://opencode.ai/docs/console/harnesses/hermes/)
- 基础回归覆盖进程、TCP 连通性和转发映射。现有代理与 Cloudflared 的应用端到端健康和开机恢复机制仍需单独验证。
- 微信采用唯一账号私聊白名单、禁用群聊及初始纯对话。配置空工具列表时发现当前版本仍恢复移动设备工具，因此额外停用 Hermes 的移动设备工具集，复核微信实际工具数为 0。后续按具体任务选择所需工具。 [Hermes 微信指南](https://hermesagent.com/docs/user-guide/messaging/weixin) · [官方插件](https://hermesagent.com/marketplace/weixin)
- Gateway 采用普通账号用户级 systemd 服务。安装程序此前记录了暂缓 Gateway 的选择，因此第一次 `--if-missing` 跳过服务，改用用户已批准的显式安装方式完成。本次官方开发环境检查还准备了额外的测试环境及 `just` 工具，后续扫码使用了已安装的应用运行时。 [Gateway 服务管理](https://hermesagent.com/docs/user-guide/messaging)
- 微信双向问答已经完成。下一步安排 Hermes Memory、Skills、定时和 SubAgent 的小规模实测。主动微信投递前确认 Home Channel 和消息范围，避免重复通知。详细顺序见 [HANDOFF.md](HANDOFF.md)。

## 2026-12-16（北京时间）

**当日历史存档** Phase 2 · Hermes CLI 安装验收通过。OpenCode Go 当时待录入凭证，后台 Gateway 和微信待部署或验证。Phase 1 的备份和恢复演练待安排。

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
| 22:49 | Hermes 系统依赖 | 用户批准后通过管理员通道安装 `git`、`xz-utils`、`libatomic1` 及必要依赖。比对实际软件包清单，新增 11 个包，既有包版本及安装状态保持一致。SSH、Tailscale、x-ui、Xray 和 Cloudflared 通过存活检查，nftables 规则及 Serve/Funnel 配置的前后快照一致。 |
| 22:57 | Hermes CLI 与独立运行时 | 以专用普通账号运行经过哈希核对的官方安装脚本，安装稳定版 `v1.0.5`（`e84079c39520`）。在登录 shell 中确认启动命令可用，验证 `--version`、`--help` 及 `hermes pm doctor`（退出码 `0`）。Hermes 使用独立 Python 3.14.9，系统 Python 仍为 3.11.2。 [官方版本](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.5) |
| 22:58 | 安装后回归 | SSH、Tailscale、x-ui 单元及 Xray、Cloudflared 进程通过存活检查，三个基线 Tailnet TCP 端口可达。监听列表和 Serve/Funnel 映射与基线一致。第一次文本比对误报了 Funnel 摘要条目的顺序变化，按配置内容复核通过。未发现 Hermes 后台 Gateway、用户服务或 cron 项。此时约有 3.0 GiB 可用内存和 32 GiB 可用磁盘，Hermes 用户数据及程序目录合计约 2.8 GiB。 |
| 23:07 | OpenCode Go 接入预检 | 普通账号的非交互 SSH 正常。已安装的 Hermes 注册了 `opencode-go`。从 VPS 请求 OpenCode Go 的公开目录，官方当前目录和 Hermes 内置入口均返回 HTTP 200、39 项；这验证了目录可达性。 [Hermes 提供商文档](https://hermesagent.com/docs/integrations/providers) · [OpenCode 模型目录文档](https://opencode.ai/docs/console/api/models/) |

### 失败、执行中和待人工授权

| 状态 | 事项 | 验证依据或阻塞 |
| --- | --- | --- |
| 待人工授权 | 后续 Phase 1 服务器变更 | 持久化目录、软件和 Swap 变更尚待各自安排与批准。标准 Rootful Docker 安装会涉及潜在主机网络变更。 |
| 待人工录入 | OpenCode Go 凭证与模型调用 | 本地环境和 VPS 的专用账号均未发现已配置的 Go 凭证。用户通过受限 SSH 终端录入已有凭证，校验订阅目录权限后保存。首次真实 Hermes 调用待验证。全量 `hermes doctor` 的待办为 API 凭证，运行时包诊断通过。局部 npm 依赖报告中等严重性提示，启用相应界面前复核上游修复。 [Hermes 提供商文档](https://hermesagent.com/docs/integrations/providers) |
| 计划 | DSH、OpenCode Go、微信和备份 | 尚待部署或验收。Meta-Harness 待两个 Agent 各自稳定后再评估。 |

### 技术决策、风险与下一步

- 已采用官方用户级安装路径。安装器构建了随包提供的 TUI 和 Web 静态资源，首次验收只启用了 CLI。需要 Compose 时再试点 Rootless Docker。 [Docker 网络评估](docs/docker-network-assessment.md)
- 两条现用 Funnel、Xray、x-ui、Tailscale、SSH 和 Cloudflared 都进入回归范围。现有证据只覆盖部分 TCP/TLS 链路。Cloudflared 的开机恢复和端到端健康、实际代理流量、上游防火墙与 IPv6 公网可达性仍需核对。
- 日报可使用公开仓库默认分支中的本文件作为进度来源。服务器变更前重新核对资源和端口，准备回滚步骤与恢复通道。 [交接](HANDOFF.md)
