---
name: evaluate-missingness
description: Measure absent values or work items and identify changes in missingness rates.
---

# Evaluate Missingness

Call review_missingness with kind data, work or package and an inputs object. Supply fields to capture columns absent from every row. Identify the population, denominator, unresolved items and whether observations are claims. Use aligned prior rates only. Show specific regressions and recoveries first. Distance has no direction. For binary items against zero the normalized divergence duplicates the missing fraction.

For example, use this request when a previously complete ID is now absent.

```json
{"kind":"data","inputs":{"data":[{"email":"a"},{"email":"b"}],"fields":["id","email"],"baseline":{"id":0,"email":1}}}
```

Use the local Repo Review MCP tools with a request object. If unavailable, use the installed swarmauri-review CLI with the operation name and request JSON on stdin. Inspect the operation with --schema when needed. Keep paths relative to the approved checkout. Follow the [decision report](../../references/report-format.md).
