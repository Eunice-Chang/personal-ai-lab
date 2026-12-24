# 微信到 VPS 的任务工作流

Personal AI Lab 用个人微信作为任务入口，由 VPS 上的 Hermes Gateway 接收消息、执行任务并把结果送回授权私聊。对话模型继续使用 OpenCode Go。Gateway 使用专用普通账号和用户级 systemd 服务，既有代理、SSH 与转发服务沿用部署基线。

```mermaid
flowchart LR
    Phone[个人微信私聊] --> Gateway[常驻 Hermes Gateway]
    Gateway --> Chat[对话与短任务]
    Gateway --> Queue[等待执行的会话消息]
    Queue --> Chat
    Chat --> Tools[公开网页与 GitHub 查询]
    Chat --> Workspace[隔离编程工作区]
    Chat --> Model[OpenCode Go]
    Chat --> Phone
    Cron[一次性或定时任务] --> Model
    Cron --> Home[微信 Home Channel]
    Home --> Phone
```

## 日常用法

- 直接发送问题或短任务。需要外部资料时，明确要求打开原文、给出来源链接并区分已经核实的信息。
- 当前任务进行时，后续消息使用已启用的自动排队配置。`/queue <任务>` 也可以明确将新请求排在后面。手机端验证时观察第二条消息是否在第一条完成后执行。
- 由调度器执行的任务有独立运行记录和投递结果。定时通知投递到已核对的微信 Home Channel。设置经常运行的任务时，需要明确时间、结果内容和目标。
- 开新会话或使用 `/stop` 前先确认当前是否有工作。原生消息排队处理同一会话的跟进请求；重要长任务的恢复还需要持久化任务记录和单独演练。

## 分批执行和验收

| 批次 | 能力 | 验收标准 |
| --- | --- | --- |
| 微信入口与常驻 | 授权私聊、systemd 常驻、会话排队、Home Channel | 核对服务启动策略、监听范围与消息入站。实际发送两条紧邻的测试任务，验证按顺序完成。 |
| 在线查询 | GitHub 公共仓库、公开网页搜索、网页正文抓取 | 用查询事件、工具结果、模型答复和来源链接交叉验证。手机确认可见结果。 |
| 无人值守 | 一次性脚本任务与一次性模型任务 | 查验调度器认领时间、模型用量、完成状态、输出记录及投递账本。一次性验收任务完成后无第二次运行。 |
| 文件和执行工作区 | 受限文本与 Python 编程工作区、文档上传、PDF 解析和成果回传 | 已通过 CLI 编程测试，微信入口已配置。继续用公开样本验证手机任务、附件传输、解析和成果返回。 |
| 开发协作 | GitHub 官方 MCP 及独立写入权限 | 先用限定仓库的只读凭证验证代码、Issue、PR 和 Actions。写操作使用独立授权和审阅机制。 |
| 多媒体 | 云端图像生成、语音转写、语音输出 | 各用一个非敏感小样本核对提供商、费用或用量和微信端接收。 |
| 长任务和恢复 | 持久队列、任务编号、状态、失败与恢复 | 验证任务在客户端离线时继续执行。对人为中断、重连、重复入站和备份恢复单独测试，再放入真实长期任务。 |

Linux 编程工作区已完成实际安全边界与真实 CLI 测试。微信入口已启用 [编程工作区 MCP](../integrations/mcp/coding-workspace.md)，支持文本文件持久存储以及隔离运行 Python。运行时工作区只读、宿主用户目录不可见、外网隔离并具有执行限额。用户可在新会话下达具体编程任务，要求保存文件、实际运行并汇报退出码和结果。手机端仍待验收。 [Bubblewrap 文档](https://github.com/containers/bubblewrap/blob/main/README.md)

### 工具权限和资源

- 微信启用的工具以实际平台工具列表为准。公开查询使用网页和 GitHub 只读工具；编程使用受限工作区的文本持久化及沙箱执行。通用终端、原生文件工具与更广第三方权限仍需能力级授权与实际验收。
- 测试按顺序运行，优先单个长任务。模型、工具、任务输出、回传分别核对，使用实际 Token、耗时和内存数据控制开销。
- 私人聊天、凭证、主机地址、文件附件和任务运行记录留在私有环境。公开仓库保留部署方法、模板与脱敏证据。
- 每次变动复查 Xray、x-ui、Cloudflared、Tailscale、SSH 和现用 Serve/Funnel 映射。Gateway 服务恢复与 VPS 开机恢复分别验收。

当前实测状态见 [PROGRESS.md](../PROGRESS.md)。配置方法参见 [Hermes 微信入口](https://hermesagent.com/docs/user-guide/messaging/weixin)、[Gateway 消息处理](https://hermesagent.com/docs/user-guide/messaging)、[公开网页查询](https://hermesagent.com/docs/user-guide/features/web-search) 和 [定时任务](https://hermesagent.com/docs/user-guide/features/cron)。
