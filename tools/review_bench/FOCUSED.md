# Focused verification and first-action latency

**Decision** — Use the single-search guide for opt-in scoped repairs. The repeat cleared every measured threshold. The first-use trial failed both speed gates and the final procedure still needs a fresh independent holdout before default activation.

## What changed

Review now accepts `brief=true` with a scoped discovery request. The brief groups proposed semantic changes, affected lines and source references. Ambiguous, incomplete or unsupported proposals fall back to ordinary inspection. The dependency evaluator also accepts explicitly named editable bindings, including those whose directories are already correct. An existing path alone does not satisfy an explicit editable requirement.

The [active skill](../../plugins/repo-review/skills/review-package/SKILL.md) asks for [one scoped search](../../plugins/repo-review/references/verify-brief.md) across the relevant symbols and providers. It requires a successful independent read. Empty, failed or contradictory searches require a direct read and further investigation. The trials measured injection of the focused guide by a harness. They did not measure automatic skill selection in a deployed plugin.

## Evidence in collection order

1. **First use of 24 fresh scopes.** Two independent Codex reviewers agreed with all 119 historical edits and three clean controls before the [protocol](FOCUSED_PROTOCOL.md) was frozen. The [original guide](results/focused/original-verify-brief.md) suggested PowerShell inspection and retry. Both arms verified all 72 proposals, but Review was 16.7% slower to first correct submission and 16.7% slower to completion. The 95% interval for action ranged from 56.6% slower to 3.5% faster. Median shell attempts stayed at four. Review had 132 unsuccessful attempts out of 272, versus 111 out of 281 in control. In the migration scopes Review made 102 attempts versus 78 in control. Exit codes alone do not establish why these attempts failed. The longest session took 51.86 seconds, V00 control repetition one. See [first design](results/focused/design.json), [sessions](results/focused/sessions.json), [coverage](results/focused/coverage.json) and [summary](results/focused/summary.json).
2. **Separate diagnostic.** Two reviewers agreed on 26 edits in six additional historical projections. The single-search instruction was frozen before 36 sessions. All 18 pairs completed successfully, with first action 41.8% faster and no unsuccessful Review shell calls. This [small diagnostic](results/search_pilot.json) did not count toward either 24-scope result.
3. **Repeat on the same 24 scopes.** New agents reran both arms. The only change in the two frozen design manifests was the verification guide. All 288 session identifiers across the two full experiments were distinct. Each full trial used one persistent MCP connection. The repeat took 1.11 seconds to initialize, with median per-task Review preparation of 35 ms included in timing. See [repeat design](results/focused_repeat/design.json), [sessions](results/focused_repeat/sessions.json), [coverage](results/focused_repeat/coverage.json) and [summary](results/focused_repeat/summary.json).

## Repeat versus ordinary Codex

| Measure | Control | Review | Median paired reduction (95% task bootstrap interval) |
| --- | ---: | ---: | ---: |
| First correct proposal | 26.52 s | 16.02 s | 39.6% (30.8–45.5%) |
| Verified completion | 26.56 s | 16.06 s | 39.6% (30.7–45.5%) |
| Total tokens including cache | 128,504 | 52,409 | 49.2% (43.2–59.2%) |
| Shell attempts | 4 | 1 | Session medians |
| Verified completions | 72/72 | 72/72 | Equal |

The first three rows show arm medians alongside within-task reductions. The scorer takes three repetitions per arm, computes the fractional reduction of the two medians per task and reports the median over 24 tasks. Both speed targets (20% and 15%) and positive lower bounds passed. The token cap was 15% growth. Median uncached tokens fell from 15,506 to 4,712. Token counts do not measure billing.

Review won 63 of 72 pairs and 21 of 24 task medians. It made 111 shell attempts, 18 unsuccessful, versus 281 attempts and 118 unsuccessful in control. In 57 of 63 Review sessions with actionable findings a single shell command sufficed. The longest session was V00 control repetition one at 66.72 seconds. Neither arm had a timeout, incorrect edit, unauthorized change or failed clean control.

| Scope | Tasks | Verified completion improvement | Scanner matches |
| --- | ---: | ---: | ---: |
| First-class registrations | 8 | 57.6% faster | 35/35 |
| Import migrations | 9 | 32.7% faster | 61/61 |
| Editable local sources | 4 | 39.6% faster | 23/23 |
| Clean controls | 3 | 9.5% slower | No false leads |

Both full experiments scored 119/119 precision and recall, with a correct top-three finding on 21/21 actionable tasks. Thresholds were 95%, 90% and 85%. No files were marked unparsed and no leads were omitted. Top-three match is a proxy for reviewer-rated usefulness. Clean cases received identical prompts after routing, so their observed difference cannot be attributed to a guidance change.

## Interpretation and replay

The repeat establishes feasibility on known integration tasks. The brief and command guidance were tested together against ordinary Codex. The two full experiments ran sequentially and the guide was selected after seeing first-use results. Ten scopes share one extraction commit and four share one dependency commit. Bootstrap intervals describe variation across these scopes. They do not adjust for shared history or selection of the procedure. A single response makes first submission and completion closely related. Verification covers the scoped edits and read-back contracts. It excludes installed runtime behavior, CI, unrelated feature work, adoption and human acceptance.

For offline scoring run test_focused_trial.py. It checks both design fingerprints, ensures only the guide changed and reproduces the summaries. For a model rerun use a new empty OUT outside the checkout. Run `python tools/review_bench/focused_cases.py OUT`, obtain two independent answers as a.json and b.json from the blind directory alone, then run `python tools/review_bench/focused_trial.py OUT freeze` followed by the same command with `run`. Each full run consumes 144 sessions. The repeat guide is archived in [repeat-verify-brief.md](repeat-verify-brief.md). The active Repo Review guide postdates both experiments. The audit writes into results/focused relative to its own script, so run a copy of focused_audit.py under OUT with an existing results directory and tools/review_bench on PYTHONPATH to preserve historical exports. The six-task pilot uses search_cases.py and search_pilot.py with a separate OUT and independent labels. Do not pool the three experiments.


## Follow-up on command reliability

The repeat recorded 18 nonzero exits among 111 Review commands across 72 sessions. Fourteen occurred in the three clean tasks. Twelve commands began with directory enumeration and two searched for retry_on_status_codes through a truncated pipeline. The remaining four were multi-file manifest reads. Seventeen exited with -1 and one with 1. The saved traces lack error output. Future focused runs retain the original exit codes and coarse output signals for diagnosis. Output signals are heuristics, not proven causes.

After the plugin rename, a scanner-only replay of the same 24 blind folders returned 21 repair routes and three scoped confirmations. Confirmation supplies matching static evidence to avoid open-ended rediscovery. The focused benchmark still requires a successful independent shell read. Portable metadata checks outside this benchmark need no shell. No new model timing or shell failure rate is established by this replay.
