# Portable development benchmarks

Install the two community benchmark distributions with their SDK
dependencies, then run their package suites from the checkout.

```powershell
python -m pytest --import-mode=importlib pkgs/50-community/swarmauri_benchmark_pythonbindings/tests pkgs/50-community/swarmauri_benchmark_repositorydevelopment/tests
```

The former tools/review_bench scripts split into reusable operations.
The Python bindings package owns the 14 fixed examples and branch replay.
The repository development package owns paired scoring and isolated execution.
The Transformers model owns local decoding. Experiments own execution order
and verified selection. Prior campaign launchers and private task logs are
excluded from distributions. Historical reports describe retired fixtures,
not fresh holdouts. See PR #6478 for the original campaign scripts.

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
`python tools/verification/audit_evaluation_providers.py` from the checkout. The script
reads the provider list from the guide and checks workspace membership,
entry points, interface classes and facade routes.


## Verify an installation

Use Python 3.11–3.15. Build matching core and base wheels before installing
the providers. Install the two plugin distributions and their dependencies
in a fresh environment. Run the commands below from the repository root.
The verification directory must contain exactly one wheel and one sdist
per plugin and community workload. Use the same checkout for all builds.

```sh
repo-review plugin doctor
swarmauri-review-bench replay
python -I tools/verification/verify_review_install.py dist
```

The verifier compares all 17 exported plugin resources with the marketplace
source, compares wheel and sdist payloads, tests two model implementations,
runs 14 Python binding examples and times nine warm replays. It creates
only a temporary marketplace. It does not install into a user's Codex home.

With all 46 measurement providers and their runtime dependencies installed,
run `python -I tools/verification/measurement_contracts.py` to check named
interfaces, parameter names, defaults and return annotations. Install mypy
and use `python tools/verification/measurement_contracts.py --static` to
check provider assignability from source. This is a focused contract check,
not a full type check of provider internals. See the original signatures in
[the migration inventory](../measurement-baseline.tsv).

An interface determines how to call evaluate. For example, precision,
recall and F1 share IConfusionMatrixMeasurement. Their objectives differ.
Use measure for a typed result carrying the provider name, unit and
defined status. Preserve undefined denominators rather than treating
them as zero.
