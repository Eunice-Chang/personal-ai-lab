# Phase 3 · DeepSeek Harness 独立部署方案

**状态：计划及预检。** 截至 2026-12-25，VPS 尚无 Node.js/npm，DSH 未安装。公网 SSH 备用通道已验证。当前官方项目处于 Developer Preview，实际部署应固定版本并单独验收。

## 当前官方选型

| 项目 | 已核对信息 |
| --- | --- |
| 官方仓库 | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) |
| npm 包 | 从 npm 官方 registry 获取的 `@deepseek-ai/dsh` 最新元数据版本 `0.3.0-rc.4`，带分发完整性字段。Node 引擎条件 `^24.22.3 || >=26.13.1`。 |
| Node.js | 官方发布索引中的 v24.24.0 LTS（Linux x64）符合上述条件。安装前再次检索并核对官方校验文件及发布包完整性。 |
| 模型 | 官方 DSH 支持自定义模型端点及 OpenAI Chat Completions 等协议。OpenCode Go 的 OpenAI 兼容 Base URL 候选为 `https://opencode.ai/inference/go/openai/v1`，实际模型 ID 从当前认证模型目录选定，先测已经在 Hermes 验证的 `deepseek-v4.1-flash`。DSH 的真实调用、工具调用兼容性尚未验证。 |
| Web 与 ACP | 官方 CLI 支持 Web、headless、ACP profile。Web 默认回环 3080，支持 `--host`、`--port`、`--no-open`。预留 `18080` 为候选端口，部署前复查。 |

## 独立运行设计

使用独立普通 Linux 用户和私有 `DSH_HOME`，将 Node、npm 应用目录、工作区与 DSH 配置文件单独管理。新账号创建及权限修改需审批。该用户不读取 Hermes 原生状态、凭证、数据库或微信文件，无 sudo 或 Docker 管理权限。公共源码通过 GitHub 共享，按需复制公共 Skill 文件并验证兼容性。

初期采用按需启动方式，只在测试窗口运行一个 DSH 任务。最近检查 VPS 有约 2.4 GiB 可用内存、约 32 GiB 磁盘，部署前再次采集。Node 堆上限可从 512 MiB 小规模试点开始，同时采样实际进程内存和总资源，根据实测调整。既有 Hermes 和网络代理服务纳入回归范围。

## 执行与验收顺序

1. **APPROVAL** 完成加密备份恢复准备，取得 DSH 专用账号及必要系统权限变更批准。核对资源、监听、代理进程和转发，记录基线。
2. **AUTO** 在获批的新账号目录准备固定版本 Node.js 官方 Linux x64 包（校验 SHA-256），再将固定的 `@deepseek-ai/dsh@0.3.0-rc.4` 安装到独立 npm 前缀，保留锁文件及来源。确认实际版本、`dsh --help` 和 `dsh --profile web --help`。安装部署时以当时的最新官方包元数据再次核对版本和引擎，使用经过选择的固定版本。
3. **AUTO** 设置私有 `DSH_HOME`，从专用工作区启动 `dsh --profile web --host 127.0.0.1 --port 18080 --no-open`（先以实际帮助核对参数）。确认实际监听只在回环，使用已有 SSH 转发访问 Web，复查其他服务。
4. **APPROVAL** 如需模型凭证，在私有 Web 设置或交互流程录入 OpenCode Go 的受限凭证。DSH 文档说明其凭证保存于本 Agent 的 `DSH_HOME` 内。使用自定义提供商设置 Base URL、协议与模型 ID，先进行一个短文本任务，再测试实际工具调用和用量。
5. **AUTO / LAB** 在独立工作区分别验证文件读写、Plugin、Skills、SubAgent、headless 和 ACP profile。对执行工具的实际隔离、凭证不可访问及失败行为进行验证。保留状态、会话、模型用量和资源证据。
6. **AUTO** 停止本轮创建且已完成工作的 DSH 进程，复查端口释放、Hermes 与代理服务状态，记录完整验收。若本轮安装失败，保留私有日志，按独立目录和进程范围恢复；账号或数据删除另行审批。

## 参考资料

- [DSH 官方 README](https://github.com/deepseek-ai/deepseek-harness/blob/master/README.md) 与 [CLI](https://github.com/deepseek-ai/deepseek-harness/blob/master/apps/cli/README.md)
- [官方模型配置](https://deepseek-harness.github.io/deepseek-harness/en/guide/providers.html)、[Web 参数](https://github.com/deepseek-ai/deepseek-harness/blob/master/apps/cli/reference/README.md)
- [npm 元数据](https://registry.npmjs.org/@deepseek-ai%2fdsh/latest)、[Node.js 发布索引](https://nodejs.org/dist/index.json)
- [OpenCode Go Harness 接入](https://opencode.ai/docs/console/harnesses)
