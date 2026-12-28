---
name: prioritize-fixes
description: Rank actionable review findings by blocking effect and shared causes.
---

# Prioritize Fixes

Pass complete review_package reports to prioritize_findings. Check the [policy](../../references/review-policy.md) and verify dependency paths before claiming leverage. Separate failures from evidence requests. Group related actions and explain what each unlocks. Recommend the smallest useful recheck.

Use the local Repo Review MCP tools with a request object. If unavailable, use the installed swarmauri-review CLI with the operation name and request JSON on stdin. Inspect the operation with --schema when needed. Keep paths relative to the approved checkout. Follow the [decision report](../../references/report-format.md).
