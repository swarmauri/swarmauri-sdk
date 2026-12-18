---
name: verify-remediation
description: Re-evaluate previously identified findings against a changed working tree.
---

# Verify Remediation

Use verify_findings with the earlier report as before and a current package request with the same policy. Omit the old revision from current. Validate [fresh evidence](../../references/evidence.md) independently. Inspect removed checks, persistent issues, regressions and unknowns before reporting closure.

Use the local Repo Review MCP tools with a request object. If unavailable, use the installed swarmauri-review CLI with the operation name and request JSON on stdin. Inspect the operation with --schema when needed. Keep paths relative to the approved checkout. Follow the [decision report](../../references/report-format.md).
