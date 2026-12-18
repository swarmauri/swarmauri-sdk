# Does automated evaluation accelerate real repair tasks?

**Decision. Keep it opt-in for scoped repairs.** In 270 independent read-only sessions, evidence plus evaluation and proposed repairs reduced paired completion time by 4.29% against plain Codex and 5.11% against evidence alone. Neither the original 20% first-action and 15% completion thresholds nor the stricter follow-up goals were met. All three arms achieved 90/90 verified submissions. These tasks demonstrate modest time savings on a selected maintenance backlog. They do not establish broad development acceleration.

## Scope and independence

The [protocol](LIVE_PROTOCOL.md) and [design](results/live/frozen.json) were frozen before timing. Thirty live task snapshots from six Git repositories contained 24 actionable tasks and six controls. No defects were planted. The 31 edits cover 20 mismatched literal versions, nine missing source typing markers and two broken relative links. Two reviewers matched the manifest and filesystem labels on all 30 tasks. A third included two fallback version assignments that the final task excludes. All disagreements were resolved before timing.

Ordinary, evidence-only and quality-assisted sessions ran in counterbalanced order within each task, three repetitions per arm. A persistent local MCP server delivered observations. The quality arm added a verdict, dimension results and concrete proposed edits. All agents had to inspect their identical scoped files independently and submit a JSON repair. The harness checked that the files were untouched, applied the exact semantic edits in memory and checked the result. It required at least one successful shell command. Exit codes alone cannot prove a command was useful. The first correct submission and completion are close because each agent has a single submission.

## Results

| Arm | Median task completion | Correct | Wrong edits | Commands | Nonzero exits |
| --- | ---: | ---: | ---: | ---: | ---: |
| Plain | 28.49 s | 90 | 0 | 391 | 140 |
| Collected evidence | 28.69 s | 90 | 0 | 385 | 138 |
| Evidence, evaluation and proposals | 26.71 s | 90 | 0 | 365 | 127 |

| Paired comparison | Completion reduction | 95% bootstrap interval |
| --- | ---: | ---: |
| Quality vs plain | 4.29% | 0.06% to 9.81% |
| Quality vs evidence | 5.11% | 0.3% to 10.4% |
| Evidence vs plain | 3.05% | −3.8% to 5.3% |

The scorer takes the median of three runs per arm per task, then the median of paired proportional changes across tasks. Ratios of the summary table medians answer a different question. Quality beat plain on 20 of 30 tasks. First-action reduction was 4.29%. Actionable scopes gained 7.78% and clean controls lost 1.08%. Token consumption fell by a paired median 7.52%. No unauthorized changes were detected. Of 405 nonzero exits across the arms, 398 were −1. The limited diagnostic categories cannot attribute most causes. The zero-failure objective remains open.

| Repository | Tasks | Quality vs plain completion reduction |
| --- | ---: | ---: |
| swarmauri-sdk | 8 | 4.6% |
| tigrbl | 13 | 10.2% |
| tigrbl_auth | 2 | −5.0% |
| tigrbl_spiffe | 1 | 34.0% |
| peagen | 1 | −8.5% |
| tigrcorn | 5 | −1.9% |

The sample favors Python release metadata. Five controls came from Tigrcorn. The task bootstrap does not adjust for related packages or repository clustering. Single-task results are descriptive only. Scopes were selected after reconnaissance. No inference about unseen issue recall or human acceptance is warranted.

## Scanner and artifact benchmarks

MCP startup took 1.33 s. Across 150 warm calls per mode (first call per task excluded), observation collection took 5.50 ms median and 9.61 ms p95. Evaluation plus collection took 6.89 ms and 10.96 ms. Timed treatment sessions include preparation and concurrent requests, excluding shared server startup. The scanner returned 31/31 expected edits, 100% precision and recall, with a matching top-three proposal in 24/24 actionable tasks. This proxy does not measure subjective usefulness. The link task supplied candidate file paths. The incremental comparison includes proposed edits and only the dimensions supported by the evidence. It cannot isolate the effects of scores, divergence or all nine dimensions individually.

Separately, 24 minimal patch files passed git apply --check without changing source checkouts. Before-and-after builds of 29 distributions confirmed each version discrepancy in wheel source or marker omission in wheel and sdist. Each candidate wheel changed only its target file and generated RECORD. A separate artifact comparison found 29 improvements and zero regressions across 58 checks including stable versions. Runtime behavior, downstream type checking and CI remain outside this static study. Review the candidate diffs against current sources before use.

## Replay

Run `python -m pytest tools/review_bench/test_live_trial.py -q` in the toolkit development environment. The test recomputes paired results from [de-identified sessions](results/live/sessions.json). Inspect [task metadata](results/live/tasks.json), [MCP timings](results/live/micro.json) and [full scores](results/live/summary.json). Raw source excerpts, reviewer messages and candidate patches stay in the local handoff. Fresh collection requires the local repositories, independent blind labels and a new freeze. Do not overwrite historical exports.

For another experiment, compare automatic verification of unambiguous static checks against mandatory independent shell inspection. Keep a separate behavioral gate for runtime claims. A warm scan already takes milliseconds, so further scanner optimization offers little margin on this workload.


## Token audit and replacement runner

The 270 sessions consumed 31,506,704 reported input plus output tokens. Every first shell command exited with −1. There were 1,141 shell attempts, 405 nonzero. Mean reported usage was 116,691 tokens per session. The 108 single-version sessions averaged 116,276. The smallest run used 62,356. The fitted association was about 22,512 additional tokens per additional command (Pearson r = 0.9805). Repeated context accounting is consistent with this pattern. The export does not separate cached input, fresh input and generation or establish the cause of the first failure.

With a 1,000-token ceiling, this workflow cannot justify launching an agent. The original runner is archived as results/live/live_trial.py.txt for provenance. The active live_trial.py run and direct modes both use local static checks. From the repository root in the toolkit environment run `python tools/review_bench/live_trial.py BENCHMARK_HOME direct` against the original local cases.json and blind directories. It reads each scope once per batch, passes only file locations and declared scope to discovery, then compares proposals to the frozen labels and performs semantic read-back. It returns nonzero on an unresolved or incorrect case. No model fallback, writes to the source folders or shell confirmations.

The [direct replay](results/live/direct.json) contains a cold CLI run, a new in-process initialization and seven warm repeats. The first 30-task batch took 2.07 seconds including process launch. The median warm batch took 0.24 seconds. All nine batches matched all 31 repairs and six clean controls. This measures static replay on the same projections. It excludes initial task selection, artifact builds, independent label creation and behavioral tests.
