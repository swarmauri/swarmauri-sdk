# Historical SDK integration trial

**Decision** — Both speed thresholds passed on this workload. Keep Review experimental for general SDK development. Use it selectively for first-class registrations. The scanner missed the legacy consumer imports and local dependency bindings, and those tasks were slower with Review.

## Prospective design

The [frozen protocol](HISTORY_PROTOCOL.md) and [design manifest](results/history/design.json) precede all timed sessions. The canonical SHA-256 digest of the manifest is `742cde208b2e25f3b4da934a173bfab8e92030f63ffcba1b06a43eaec4248483`. An earlier untimed manifest was superseded after sorting Python imports. No grading changes, discarded responses or reruns occurred after timing began. Two independent Codex reviewers solved all 24 scopes from their supplied files and task descriptions. Both matched all 97 historical edits and three clean controls before timing.

One initialized stdio MCP connection served 72 treatment sessions. Initialization took 1.31 seconds once. Per-task treatment preparation took 61 ms at the median and was included in the timing. The harness provided the scanner report and skill to Codex. All 144 fresh sessions successfully inspected their workspaces. Neither arm had a timeout, unauthorized change or incorrect edit. The longest session was the H02 control at 49.28 seconds. The independent audit reapplied the semantic patches and verified all 144 outcomes against static contracts.

## Results

| Endpoint | Control median | Review median | Median paired reduction | 95% bootstrap interval | Rule |
| --- | ---: | ---: | ---: | ---: | --- |
| First correct proposal | 32.96 s | 21.48 s | 29.4% | 4.7% to 44.0% | ≥20%, lower bound positive |
| Verified completion | 33.00 s | 21.49 s | 29.6% | 4.7% to 44.0% | ≥15%, lower bound positive |
| Tokens including cached input | 155,802 | 106,608 | 28.8% | −0.8% to 42.5% | ≤15% growth |
| Correct completions | 72/72 | 72/72 | Equal | — | No loss |

Session medians and median paired reductions use different denominators. The scorer takes the median of three repeats for each task and arm before calculating each fractional reduction. Review was faster in 53 of 72 pairs and 18 of 24 task medians. The two time endpoints are highly correlated because agents submit a single proposal. The confidence intervals support a positive speed effect under task resampling. They include effects smaller than the target sizes. Median uncached tokens rose from 16,932 to 17,251, so the total token result does not demonstrate billing savings.

| Scope | Tasks | Verified completion | Required changes found |
| --- | ---: | ---: | ---: |
| First-class facade rollout | 12 | 47.0% faster | 54/54 |
| Consumer import migration | 6 | 3.4% slower | 0/39 |
| Local uv dependency resolution | 3 | 47.7% slower | 0/4 |
| Already integrated facade | 3 | 5.2% faster | No false leads |

All 54 reported findings matched required edits, exceeding the 95% precision target. Recall reached only 54/97 (55.7% versus 90%). A matching lead appeared in the top three on 12/21 actionable tasks (57.1% versus 85%). No files were reported unparsed and no leads were truncated. The scanner checked already known standalone imports, whereas the historical migrations still used the legacy kernel. It had no matching rule for editable uv source paths. Agents recovered the gaps through normal inspection. The top-three metric here measures exact historical matches, a proxy for independent usefulness review.

## Limits and next decision

These are real SDK files and historical edits in bounded projections. Fifteen tasks come from the same extraction commit and 24 tasks span just five change commits. The first-class rollout tasks account for half the sample. Excluding the 12 affected facade scopes leaves a descriptive median completion improvement of 0.16%. The sample includes shared package lineages and cannot stand in for a new independent multi-domain holdout. We measured semantic patch submission and parsed Python and TOML verification. We did not measure installed runtime behavior, arbitrary code generation, human acceptance or downstream rework.

Prioritize explicit legacy-to-standalone import mapping and workspace-aware dependency checks before testing fresh changes. Retain the separate 20-review adoption pilot requirement for default activation.

## Reproduce

Use the SDK checkout with the pinned Git history, the local Review toolkit with MCP, Python 3.11+ and an authenticated Codex CLI. From the repository root use a new empty directory OUT outside the checkout.

1. Run `python tools/review_bench/history_cases.py OUT`. Give only the blind directory to two independent reviewers. Each should write an object of task IDs to answer objects, saved as a.json and b.json under OUT.
2. Run `python tools/review_bench/history_trial.py OUT freeze`. Review the design hash and preserve the manifest before timing.
3. Run `python tools/review_bench/history_trial.py OUT run` for 144 sessions. Keep raw traces and IDs private.
4. Run `python tools/review_bench/history_audit.py OUT` to check inputs, verify outcomes and regenerate the [summary](results/history/summary.json), [sessions](results/history/sessions.json) and [coverage](results/history/coverage.json). Preserve existing exports before replacing them.
5. The offline test in test_history_trial.py recomputes the recorded summary from anonymous observations without model calls.
