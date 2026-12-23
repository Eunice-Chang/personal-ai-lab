# GitHub 公开仓库搜索工具

## 范围

`github_public_search.py` 通过 MCP stdio 提供一个只读工具 `search_public_repositories`。它使用 Python 标准库向 GitHub 公开仓库搜索 API 发出 HTTPS GET 请求，每次返回最多 10 个仓库的名称、链接、描述、Star 数、语言和更新时间。无需 GitHub 凭证。服务以专用普通账号运行，无需监听宿主机端口。

工具只接受搜索词、最低 Star 数、排序及数量。地址、请求方法及返回数量均受代码限制。GitHub 错误会作为工具错误返回，服务不会自动重试。仓库描述是外部数据，模型应将其作为查询结果处理。

## 本地验证

在项目根目录执行 `python -m unittest discover -s tests -v`，检查 MCP 握手、工具列表、固定查询地址、结果限制、越权参数拒绝及 HTTP 失败行为。真实 GitHub 查询和 Hermes 调用需要网络，分别记录实测结果。

## Hermes 接入方法与验收

以下是配置模板，已在 VPS 的 Hermes `v1.0.5` 验证。脚本部署到专用用户可写的应用目录，使用已验证的 Python 绝对路径替换下面的示例路径。微信入口仅开放该工具所属的工具集，并保留现有微信授权和移动设备工具限制。

```yaml
mcp_servers:
  github_public:
    command: /usr/bin/python3
    args:
      - /path/to/private-user-app-directory/github_public_search.py
    timeout: 20
    idle_timeout_seconds: 120

platform_toolsets:
  weixin:
    - mcp-github_public
```

1. 重新检查 VPS 基线、Gateway 的连接状态与是否正在执行任务。核对安装版本中 MCP 配置和平台工具集的实际解析方式。
2. 备份 Hermes 私有用户配置，校验部署脚本哈希并在 VPS 执行独立真实查询。合并相应 YAML 子项，保留其余用户配置。
3. 依据官方 MCP 配置热加载机制等待服务发现工具。核对微信有效工具列表及现有权限。需要中断服务时遵循项目审批流程。已有会话可通过受控的新会话或工具重载刷新能力。
4. 使用默认模型通过 Hermes 执行限轮次小规模查询。检查结构化工具调用、真实工具结果和含来源链接的自然语言回复。如继续出现 DSML 文本，单独验证 OpenCode Go 的工具调用兼容性及其他可用模型。
5. 用户通过微信发出小规模查询，核对手机回复和服务器会话中实际的结构化调用与工具结果。复查资源、连接状态及既有服务。
6. 如果配置或验收失败，将私有配置恢复至变更前备份，按实际热加载能力核对恢复后的微信工具权限。保留失败证据的脱敏摘要。

2026-12-23 已验证 VPS 真实查询、Hermes 默认模型结构化调用、Gateway 热加载、微信有效工具列表及手机端到端任务。实际微信查询触发 3 次 GitHub 搜索，返回 30 个不同的公开仓库，最终 3 个推荐项目的链接与 Star 数均与真实工具结果精确一致。本次安装版本接受 `connect_timeout: 10`，但日志提示该字段已弃用，所以后续部署模板采用内部默认值。实际时间和证据见 [PROGRESS.md](../../PROGRESS.md)。

## 官方资料

- [Hermes MCP](https://hermesagent.com/docs/user-guide/features/mcp)
- [Hermes 工具集](https://hermesagent.com/docs/reference/toolsets-reference)
- [GitHub REST API — Search repositories](https://docs.github.com/en/rest/search/search#search-repositories)
- [MCP 2025-11-25 规范](https://modelcontextprotocol.io/specification/2025-11-25)
