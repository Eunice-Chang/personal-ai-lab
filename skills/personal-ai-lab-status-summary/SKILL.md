---
name: personal-ai-lab-status-summary
description: Summarize verified Personal AI Lab deployment evidence and the next action without inferring completion.
version: 1.0.0
---

# Personal AI Lab 状态摘要

根据当前任务提供的证据生成一份简短的部署状态摘要。只使用实际提供的证据；资料不足时使用 `PENDING`，实测失败时使用 `FAIL`，验收通过时使用 `PASS`。

按以下四行输出（保留第一行标识，并用当前任务的内容替换括号中的说明）。

```text
PAL_STATUS_SUMMARY_V1
STATUS: [PASS / FAIL / PENDING]
EVIDENCE: [实际验证依据]
NEXT: [下一项具体行动]
```

保留必要的时间、数量和验证依据。不要包含真实密钥、凭证、私人聊天内容、服务器地址或未经授权的内部资料。此技能只处理输入的证据，无需调用外部工具。
