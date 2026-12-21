---
name: compare-revisions
description: Compare revisions or implementations for regressions, complementary capabilities, Pareto tradeoffs and verified references.
---

# Compare Revisions

For multidimensional evidence, use `evaluate_quality` with aligned snapshots and the target last. Follow [quality comparisons](../../references/quality.md). Keep each criterion ID and policy stable. Inspect the exact changes and mandatory blockers before comparing scores. Recheck every suggested repair against the target.

For package readiness, use review_scope with base for changed paths. Obtain real before and after review_package reports for the same policy and package. Pass both to compare_reviews. Report added and removed criteria separately. Never count a disappeared check as resolved. If no baseline is available report current findings only.

Use the local Repo Review MCP tools with a request object. If unavailable, use the installed swarmauri-review CLI with the operation name and request JSON on stdin. Inspect the operation with --schema when needed. Keep paths relative to the approved checkout. Follow the [decision report](../../references/report-format.md).
