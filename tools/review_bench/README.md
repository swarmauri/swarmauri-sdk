# Offline evaluation checks

Use the workspace editions of swarmauri_core and swarmauri_base and the
[portable providers](../../docs/portable-evaluation.md). From the checkout,
install the benchmark dependencies in a dedicated Python 3.13 environment
with a current uv. In PowerShell run the following from the repository root.

```powershell
Push-Location pkgs
uv sync --package swarmauri_toolkit_review --extra mcp --package swarmauri_evolutionstrategy_costaware --package swarmauri_measurement_confusionmatrix --package swarmauri_measurement_precision --package swarmauri_measurement_recall --package swarmauri_measurement_hitrateatk --package swarmauri_measurement_relativereduction
Pop-Location
pkgs/.venv/Scripts/python.exe -m pytest tools/review_bench -q
```

## What runs

- The scorer tests compare actionable findings with gold labels. Missing
  completion times consume the full task budget. Only matched runs enter
  the paired task medians.
- The branch replay uses the saved outcome matrix from 150 expressions for
  module bindings under unknown conditions. Each expression has 32 regression
  checks and eight development checks. Two model proposals are stored as
  inert strings. The replay exercises the four original selection rules and
  the subsequent cost-aware policy. It tests selection parity without
  executing expressions, generating tokens or selecting on holdout outcomes.
- The isolated runner tests use simulated tokens and a historical five-slot
  adapter receipt. Live local mode accepts the two candidate roles and
  optionally a single reconciliation role. A fixed SQLite ledger reserves the
  whole wave before inference. Each slot allows up to 600 framed input tokens
  and 400 generated tokens. There are no model calls for orchestration.
  The ledger only covers this adapter. It does not account for outside
  conversations or arbitrary user callbacks.

## Staging comparison

On Windows with Python 3.13, the original branch harness and installed SDK
each evaluated 102 candidates, passed all 40 development and regression checks
and produced the same source. Eight paired runs alternated execution order.
The medians were 152.90 ms for the original and 153.25 ms for the SDK.
These timings include running the original case checks. The archived matrix
replay skips that execution and cannot reproduce those timings.

This comparison supports selection parity on a single task. It provides no
evidence of a speed improvement or generalization to new development tasks.

## Binary profile comparison

For n aligned binary checks and h disagreements, Euclidean distance is
sqrt(h) and mean Jensen-Shannon divergence is h ln(2) / n nats. The SDK
uses these identities for known Boolean coordinates. The fractional data
path still evaluates probability distributions. Unknown coordinates stay
outside the comparison denominator.

Four alternating runs compared the previous missingness-based path with the
binary implementation on all 256 ordered pairs of four-check profiles.
The complete result dictionaries agreed for every pair. Median time for a
batch was 95.04 ms before and 2.72 ms after on the staging machine. These
numbers measure in-memory comparison only. The exhaustive test in the
composite evaluator package checks the distances without a timing threshold.

To check the 51 installed providers, install the staging facade and run
`python tools/review_bench/audit_providers.py` from the checkout. The script
reads the provider list from the guide and checks workspace membership,
entry points, interface classes and facade routes.
