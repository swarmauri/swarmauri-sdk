# Coverage-routed SDK integration trial

**Keep Swarmauri Review opt-in.** Both new evaluators found the intended changes, and median verified completion cleared the 15% threshold. The first-action and reliability requirements failed. Use the recommendations as leads and retain independent shell verification.

## Design

Two independent Codex reviewers matched all 81 edits and three clean decisions before timing. The [frozen protocol](INTEGRATION_PROTOCOL.md) and [manifest](results/integration/design.json) have a canonical design digest of `3dc17409ff4aa175f51e156b47b012ddb5bc8ff5f2817805fae7cdaf920c5f72`. No timed answers were discarded, regraded or rerun. The harness ran 72 randomized pairs in 144 separate read-only Codex sessions with the same base prompts, model and SDK authoring guidance. A single MCP connection initialized in 1.61 seconds. Median treatment preparation was 32 ms, included in timing. The harness chose focused checks using task instructions, and injected Review guidance only for the 21 actionable scopes. Agents in the three clean scopes received the ordinary prompt after inspection routing.

Each task used real SDK content. The 24 scopes included 353 file instances from five change commits. Twelve scopes share extraction commit 2b6c7eedc. Some package families and change lineages recur across experiments. The tasks use fresh file-level edits, including pre-move consumer manifests at their new paths. The experiment measures static semantic edits in scoped snapshots. It does not establish lineage-independent productivity, installed runtime behavior, developer acceptance or the effectiveness of autonomous tool selection.

## Measured outcomes

| Endpoint | Control median | Review median | Paired reduction (95% bootstrap interval) | Decision |
| --- | ---: | ---: | ---: | --- |
| First correct proposal | 24.34 s | 19.27 s | 16.09% (10.10–26.76%) | Below 20% |
| Verified completion | 24.36 s | 19.30 s | 16.14% (10.29–26.82%) | Passed 15% with positive lower bound |
| Total tokens | 128,786 | 105,389 | 23.44% (15.74–31.89%) | Passed overhead limit |
| Verified sessions | 72/72 | 70/72 | Two fewer | Failed parity |

Arm medians include the budget penalty. The scorer compares median times over three repetitions per arm and task, then takes the median fractional reduction across 24 tasks. It bootstraps tasks 10,000 times. Review won 56/72 pairs and 20/24 task medians. The longest session was R04 control repetition one at 55.78 seconds. No timeouts or unauthorized changes occurred. Median uncached tokens increased from 15,711 to 16,173, so the total token reduction does not prove monetary savings.

R19 and R20 in repetition two each returned the correct dependency patch after two shell attempts with exit code −1 and no successful inspection. The harness records an incorrect edit penalty for any unverified response. This triggered both the completion parity and safety gates. The four failed commands did not provide enough evidence to attribute their failure to a particular cause. All 144 objects matched the expected semantic changes when checked for content alone. That diagnostic does not override the two 120-second penalties in the frozen score.

| Task type | Scopes | Required changes found | Verified time reduction |
| --- | ---: | ---: | ---: |
| First-class registration | 7 | 28/28 | 46.6% |
| Legacy imports | 8 | 23/23 | 14.8% |
| Local sources | 6 | 30/30 | 5.6% |
| Clean controls | 3 | No false findings | 9.2% |

Precision and recall both reached 81/81. The first three leads contained a correct edit on 21/21 actionable scopes. This is an exact-match proxy for usefulness. No trial file was unparsed and no lead was truncated. The two new checks also recovered all 43 previously missed changes on the older regression set. The different task mixes prevent attributing timing differences between trials solely to the new code.

## Operational limits

The in-memory index retains immutable file facts during the MCP process, with live path and relationship checks on every call. The standalone flag requires an explicitly scoped independent consumer. Missing or ambiguous owners, unsupported syntax, partial coverage and empty results route to ordinary inspection. The live SDK dependency probe read 701 manifests in 0.88 seconds. A full-tree Document migration probe took 5.15 seconds then 3.32 seconds on repeat. It returned inspect because an unrelated layout_engine initializer constructs __all__ dynamically. Prefer narrow scopes containing the consumer and relevant providers. Investigate failed shell reads and retry a simple scoped file read before submission in the next prospective experiment.

## Replay

Use an empty OUT directory outside the repository, Python 3.11+ with the local toolkit and MCP extra, authenticated Codex and the pinned Git history. Preserve existing exports before running the audit.

1. Run `python tools/review_bench/integration_cases.py OUT`. Give each reviewer only the blind directory. Save independent task-to-answer objects to a.json and b.json in OUT.
2. Run `python tools/review_bench/integration_trial.py OUT freeze`, then `python tools/review_bench/integration_trial.py OUT run`. This consumes 144 model sessions.
3. Run `python tools/review_bench/integration_audit.py OUT` to replay the frozen verification and export the [summary](results/integration/summary.json), [session timings](results/integration/sessions.json) and [coverage](results/integration/coverage.json).
4. Run test_integration_trial.py to recalculate the summary offline without model calls.
