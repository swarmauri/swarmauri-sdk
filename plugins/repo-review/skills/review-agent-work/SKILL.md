---
name: review-agent-work
description: Compare a delivered task with its original requirements and independently assess evidence of completion.
---

# Review Agent Work

Recover explicit requirements from the original task. Pass IDs as requirements and relative artifact paths as supplied to review_work. Use absent only for observed omissions. Inspect [evidence](../../references/evidence.md) and relevant tests independently. Presence alone never establishes behavior. Report which criteria remain unverified and why.

Use the local Repo Review MCP tools with a request object. If unavailable, use the installed swarmauri-review CLI with the operation name and request JSON on stdin. Inspect the operation with --schema when needed. Keep paths relative to the approved checkout. Follow the [decision report](../../references/report-format.md).
