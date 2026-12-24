# Personal AI Lab

Personal AI Lab 是一个个人 LLM 应用工程实验室。本地通过 ChatGPT Work 和 Codex 协作，VPS 承担长期或资源密集的 Agent 任务。当前已完成 Hermes CLI、OpenCode Go 模型调用、后台 Gateway、个人微信双向问答、GitHub 只读搜索、Memory、Skills、一次性脚本型 Cron 和 SubAgent 专项验收。实际进度见 [PROGRESS.md](PROGRESS.md)，接手任务见 [HANDOFF.md](HANDOFF.md)。

## 目标架构

| 层 | 设计 |
| --- | --- |
| 入口 | 本地 ChatGPT Work 和 Codex。个人微信经过授权，可在 VPS 上使用公开查询和任务回传。 |
| Agent | 优先独立部署 Hermes 和 DeepSeek Harness。各自保存原生状态、会话和记忆，按任务选择 Agent。 |
| 模型 | OpenCode Go 作为首个候选供应商。使用各 Agent 官方支持的配置验证兼容性。 |
| 项目协作 | 共享项目文件、公共 Skill 源文件、任务进度、交接和成果。接口包括 CLI、ACP、MCP 或 API，按实测选用。 |
| 基础设施 | 现有 Debian VPS、Tailscale 与 SSH。已部署的网络服务是部署回归基线。 |
| 迁移与归档 | GitHub 公开仓库保存技术档案和模板。私有项目数据、备份密钥和 Agent 状态通过独立渠道管理。 |

两个 Agent 独立稳定运行后再选型 Meta-Harness。每项任务可以临时指定协调 Agent。微信、文件同步、备份和跨 Agent 接口的部署顺序见 [ROADMAP.md](ROADMAP.md)。

## 从哪里开始

- [协作与变更规则](AGENTS.md)
- [部署进度](PROGRESS.md) · [交接](HANDOFF.md) · [变更记录](CHANGELOG.md)
- [Docker 网络兼容性评估](docs/docker-network-assessment.md)
- [从 SSH、Tailscale 到 Docker 的入门笔记](learning/01-ssh-tailscale-docker.md)
- [从 Hermes CLI 理解安装、进程和服务](learning/02-hermes-cli-and-processes.md)
- [从微信理解 Gateway 和后台服务](learning/03-hermes-gateway-and-weixin.md)
- [Hermes Memory、Skills、Cron 与 SubAgent](learning/04-hermes-memory-skills-cron-subagent.md)
- [Personal AI Lab 状态摘要 Skill](skills/personal-ai-lab-status-summary/SKILL.md)
- [微信到 VPS 的任务工作流](docs/wechat-task-workflow.md)
