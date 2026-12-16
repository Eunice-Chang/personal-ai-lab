# 部署路线

以下为计划。进度以 [PROGRESS.md](PROGRESS.md) 中的证据为准。

| 阶段 | 交付与验收 |
| --- | --- |
| 1 基础设施 | 建立非交互 SSH 管理通道。核对网络、资源、Swap 和依赖。专用账号、最小化运行方式、持久化目录和公开项目档案就绪。做一次隔离恢复。 |
| 2 Hermes | 按官方支持方式独立部署，验证 OpenCode Go 调用、后台运行、私有访问、Memory、Skills、定时和 SubAgent。测资源。个人微信完成扫码、用户授权和白名单内双向消息。 |
| 3 DeepSeek Harness | 独立部署，实测 OpenCode Go、私有 Web UI、插件、Skills、SubAgent、CLI 和 ACP。记录支持范围和资源占用。 |
| 4 本地与云端协作 | 验证公共工作区、GitHub 协作、Codex 任务交接和 ChatGPT Work 可用接口。评估 Syncthing 的同步范围、冲突和恢复。 |
| 5 Meta-Harness | 两个 Agent 独立稳定后调研届时方案。实测接入、切换、按需启停和新增 Agent。 |
| 6 深度协作 | 评估公共 MCP、任务 API、A2A 或适配器。演练多 Agent 并行、交接、临时协调和统一微信入口，按需引入知识库和 RAG。 |
| 7 最终验收 | 验证功能、权限、负载、既有网络服务、备份恢复和 VPS 迁移。整理完整技术文档和学习笔记。 |

Phase 1 的具体接手顺序见 [HANDOFF.md](HANDOFF.md)。
