# Hermes Memory、Skills、Cron 与 SubAgent

本次实验在同一个已部署的 Hermes Agent 上完成。模型服务仍使用 OpenCode Go 和 DeepSeek V4.1 Flash。四种能力分别处理跨会话状态、可重复的方法、定时触发和任务委托。

## 1. Memory（记忆）

LLM 每次请求接收当前上下文。要让 Agent 在新会话中记得已经学到的事实，Harness 可以把重要信息持久化，并在后续会话开始时提供给模型。Hermes 的内置 Memory 使用独立的 `MEMORY.md` 与 `USER.md` 存储经过筛选的笔记与用户偏好，保存动作由 `memory` 工具处理。

本次实际调用 Memory 工具写入一条 Personal AI Lab 的访问规则。随后开启独立 CLI 会话，查询已保存的规则。新会话没有收到规则标识，也没有调用工具，仍然准确返回了原规则。我们同时核对持久记忆文件、两次会话和实际工具调用记录。记忆内容会占用模型上下文，所以只值得长期保留的项才应保存。

- **验证与排障** 先检查工具是否实际成功、`MEMORY.md` 是否有对应条目，再启动新会话复查。Hermes 可能只保留系统提示哈希，数据库不一定包含提示全文。记忆写入审批、容量不足，以及会话未刷新，都可能影响结果。
- **迁移** 将所属 Agent 的原生 Memory 与必要配置一同纳入私有加密备份，恢复到其独立的 Hermes Home，再做跨会话的真实回忆测试。
- **LAB** 让 CLI 记住一条有实际价值的项目约定。开启新会话，用自己的问题让 Hermes 回忆该约定。 [官方 Memory 文档](https://hermesagent.com/docs/user-guide/features/memory)

## 2. Skills（技能）

Skill 是一份供 Agent 在执行特定任务时加载的方法说明。它通常用带 YAML 元信息的 `SKILL.md` 表达。模型识别相关技能后，通过 `skill_view` 读取详细内容，再按照步骤完成任务。这样可以复用部署规范、验证流程和报告格式，同时控制每次请求的上下文长度。

本次编写并部署了 [Personal AI Lab 状态摘要 Skill](../skills/personal-ai-lab-status-summary/SKILL.md)。它要求按统一格式输出真实部署证据。实际 CLI 会话调用 `skill_view` 读取完整 Skill，并成功生成四行格式的摘要。源文件与部署文件的 SHA-256 哈希一致，测试中没有发生 Skill 修改工具调用。

- **验证与排障** 检查名称和 `SKILL.md` 的元信息，核对源文件与部署哈希，确认实际出现 `skill_view` 的成功结果。若没有加载，检查工具权限和任务的匹配程度。
- **迁移** 将公共 Skill 源文件纳入 GitHub，部署时复制到对应 Agent 的受支持 Skill 目录，分别验证框架兼容性。
- **LAB** 向 Hermes 提供一项实际测试证据，明确要求使用状态摘要 Skill，观察它如何按固定格式组织结果。 [官方 Skills 文档](https://hermesagent.com/docs/user-guide/features/skills)

## 3. Cron（定时任务）

Cron 负责在指定时间唤醒任务，属于 Harness 的调度层。Hermes 可以用 Agent 和模型生成结果，也可以用脚本直接执行确定性工作。Gateway 负责后台调度与结果投递，Home Channel 指定对应消息入口的默认收件会话。

本次核对 Home Channel 与唯一授权的微信私聊一致。随后创建一个仅执行一次的脚本型 Cron 任务，输出验收标记。它于北京时间 10:23:55 被调度器认领，10:24:06 完成，执行账本状态 `completed`，投递结果 `delivered`。执行后任务自动禁用并留下输出文件。本次脚本模式不启动模型，模型消耗为 0；平台账本确认投递，手机端阅读状态及模型型 Cron 另行测试。

- **验证与排障** 通过 `hermes cron list --all` 查看任务状态，再核对脚本输出、执行账本及投递结果。任务可能在调度器下一轮轮询时才开始，计划时间和实际认领时间应分别记录。消息未送达时检查 Home Channel、账号授权和平台连接。涉及持续或模型驱动的任务，还要核对执行频率、工具范围和模型用量。
- **迁移** 单独保存任务定义、脚本及加密的渠道配置，恢复时明确是否重启任务，核对下一次执行时间，避免重复推送。
- **LAB** 观察本轮测试通知和已完成的一次性 Cron 记录，理解计划、实际执行及投递三个环节。 [官方 Cron 文档](https://hermesagent.com/docs/user-guide/features/cron)

## 4. SubAgent（子智能体）

SubAgent 由当前 Agent 委托一个独立模型会话来处理明确的子任务。父 Agent 提供任务目标、必要上下文和限制，子 Agent 使用自己的上下文完成任务，再把结果返回给父 Agent。这样的委托适合拆解复杂工作，但每个子任务都可能增加模型用量和运行资源。

本次通过 `delegate_task` 实际启动了一个子 Agent，要求独立完成简单算术检查。父 Agent 调用委托工具一次，子 Agent 进行了一个模型 API 请求且没有工具调用，结果正确并正常结束。两个会话各自有独立用量记录。父会话用了约 6205 tokens，子会话用了 770 tokens。

- **验证与排障** 确认父会话存在真实 `delegate_task` 调用、子会话实际创建、状态为 `completed` 且结果返回父会话。遇到超时或错误时，检查子任务的上下文、模型、工具范围和并发数量。
- **迁移** 保留 Agent 的委托配置和共享任务交接格式，分别验证新服务器的子任务权限及用量。Hermes 的 SubAgent 使用 Hermes 自己的委托机制，跨 Hermes 和 DeepSeek Harness 的协作仍需独立接口验收。
- **LAB** 选择一个具有独立推理价值的小任务，请 Hermes 仅委托一个子 Agent，并查看实际委托结果。 [官方 SubAgent 文档](https://hermesagent.com/docs/user-guide/features/delegation)

## 资源和权限

四项任务依次进行，实际 8 次模型 API 请求（包括唯一子 Agent）。共有 24212 输入 tokens（含 11520 缓存读）和 355 输出 tokens。采样期间系统可用内存最低为 2393 MiB，Gateway cgroup 内存最高为 583 MiB，Swap 未使用。测试通过后微信仍只开放 GitHub 公开仓库搜索工具，Memory、Skills、Cron、SubAgent 的微信工具入口仍禁用。具体各项时间、资源和模型用量见 [PROGRESS.md](../PROGRESS.md)。
