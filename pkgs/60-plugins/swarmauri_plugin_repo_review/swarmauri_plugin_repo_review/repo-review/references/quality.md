# Compare quality snapshots

Collect scoped results before calling `evaluate_quality`. The tool evaluates the observations you supply. It cannot authenticate evidence references or run tests. Use verified only after independent confirmation. Use claimed or unavailable when evidence is weaker. Use null for unknown values. Exclude an item with applicable=false only when the policy establishes that exemption.

Request example for one subject. Supply the inner object as the CLI body, or as the MCP request argument.

```json
{
  "snapshots": [{
    "context": {
      "subject": {"kind":"api","id":"client","revision":"v1"},
      "scope":"queries","policy":"api-v1","run_id":"run-1"
    },
    "criteria": [{
      "dimension":"missingness",
      "expectation":{"id":"query","expected":"present","source":"spec"},
      "values":[true],
      "evidence":{"location":"api.log","revision":"v1","method":"probe","level":"observed"}
    }]
  }]
}
```

For a comparison supply two or more snapshots, with unique subject and revision pairs. Preserve scope, subject kind, policy, versions, baseline and expectations. Each comparison runs from an earlier snapshot to the last. Up to 32 snapshots and 2,000 criteria are supported per call.

| Dimension | Ordered values |
| --- | --- |
| missingness | present flag |
| correctness | actual, expected |
| consistency | left value, right value |
| conformance | compliant flag |
| coverage | exercised flag |
| freshness | age in seconds, maximum age in seconds |
| redundancy | duplicate flag, intentional flag |
| drift | current value, baseline |
| verifiability | reproduced flag, independent flag |

Use actual booleans for flags. Keep inputs free of secrets. Distinguish coverage of the evaluation itself from the exercised units in the coverage dimension. Changes are based on pass/fail outcomes. A lower raw missingness, redundancy or drift rate means fewer adverse events. All quality coordinates increase with passing checks.

Report the target verdict, regressions, improvements, unknowns and first actionable blocker. Inspect the cited reference before adapting it. The frontier preserves tradeoffs and does not establish release readiness. The best observed combination may be incompatible. Never describe a proposed combination as verified.


## Choosing the next step

Read `convergence.route` before proposing a repair. Inspect unknown
evidence first. Reconcile using the verified references when available.
Discover a new approach for requirements that failed across all revisions.
Complete applies only to this observed population. Always check the target
verdict and gates separately.

Each population entry includes `deficiency`, the weighted root mean square
distance from ideal quality. Zero means every included dimension passed.
A null value means a complete comparison is unavailable. Without explicit
weights every applicable dimension has equal weight.
