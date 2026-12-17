# Paired rollout discovery trial

## Question and scope

Does starting a Codex development task with Swarmauri Review reduce time to a correct repair when the developer must find the integration gaps? The [previous experiment](TRIAL.md) supplied the relevant source and enumerated editable fields. Here the agent gets a release goal, a working directory and a line-edit format. Both arms have to use shell inspection to see the source. Neither gets the injection list, the gold patches or reviewer labels.

This is one controlled task family, provider rollout repair. Each of 24 generated repositories has 47 files including 12 provider projects drawn from SDK contracts at fc17b6c04ce41983dd2145920f811e60bb035391, four workflows, their regression suites, a facade registry and runtime loader. The provider bodies and consumers are synthetic. A seed selects four to six defects per affected repository. Two clean repositories check unnecessary edits. Cases share templates and provider names, so treating the 24 groups as independent can overstate generalizability. This is a development experiment with previously seen contracts.

Two independent Codex reviewers received only the 24 workspaces as path-to-text mappings. Each returned one path per defect. Both matched all 112 injected defects by file and multiplicity before timing. The reference patches and isolated execution, rather than reviewer opinions, define the required behavior.

## Protocol

- Run three repetitions of each pair in fresh ephemeral Codex sessions, gpt-6.3-astra, read-only shell, identical base prompt and files. Randomize order within each repetition with 12 review-first pairs and 12 control-first pairs. Up to three pairs run concurrently. The agents receive separate directories. The read-only policy blocks changes. A separate harness applies validated edits.
- One local MCP stdio process and initialized client serve the entire experiment. Before timing, confirm that a second call observes a newly created file. For each treatment session the harness calls review_scope on a fresh workspace and includes the returned static leads and review-package skill in the prompt. No precomputed discovery reports are reused. The agent does not control MCP call selection. The experiment measures the combined report and skill effect. It does not isolate the effect of persistence, nor does it measure interactive plugin adoption.
- Include MCP request latency, agent startup, inspection, response and verification. Report MCP startup once separately. Timing starts after writing identical fixtures. Action time ends at the first submitted patch containing a correct edit, or an empty patch on a clean case. This is a single proposal, so it also approximates time to the final answer. The harness applies canonical substitutions only. A Python process isolated from site packages loads the registry, runs every workflow, checks its return values and runs all 12 test functions. The trial counts a 120-second overrun or failed endpoint as 120 seconds. Token counts include cached input and output. They do not measure billed cost.
- Apply the original [scorer](score.py) to the 144 observations. Take median time over the three repetitions per arm/task, then median of 24 fractional reductions. Bootstrap 10,000 times by task. Require at least 20% faster first action and 15% faster verified completion with positive lower bounds, no accuracy regression, no extra incorrect edits or unauthorized changes and at most 15% token growth.
- Preserve the original strict grading. After observing that legitimate compatibility aliases were rejected, add an explicitly exploratory equivalence replay. Accept a narrow set of additional AST-equivalent aliases, validate the submitted registry edit order, and rerun the canonical runtime checks equally for both arms. Replay completion adds fresh verification latency to original action time. No untrusted model-proposed source is executed. Prefer the equivalence check for interpreting engineering correctness. The original strict score overstates failures when extra compatibility bindings are harmless.

## Reproduction

Run with Python 3.11+ in an environment with the local toolkit and MCP extra, authenticated Codex CLI and access to the pinned Git objects. Use a new empty directory OUT outside the SDK checkout. Full runs consume 144 model sessions.

1. Run `python tools/review_bench/discovery_cases.py OUT`. Provide only blind.json to two separate reviewers. Save path arrays by workspace ID in panel1.json and panel2.json. Include a path once per separate defect and an empty array for a clean case.
2. Run `python tools/review_bench/discovery_trial.py OUT`. Keep private answers, agent traces, workspaces and thread IDs out of the repository.
3. Run `python tools/review_bench/discovery_audit.py OUT` for a fresh replay and anonymous export. Replayed verification latency varies. The saved sessions allow deterministic recalculation of reported metrics without further model calls.

## Findings from the December 17 run

Review accelerated this discovery workload. Keep it opt-in because both time improvements fell below the original targets. The earlier short task showed a slowdown. Workload and tool delivery changed together, so the reversal cannot be attributed to persistence alone.

| Endpoint | Ordinary Codex | With Review | Median paired reduction (95% task bootstrap interval) |
| --- | ---: | ---: | ---: |
| First correct proposal | 38.57 s | 32.66 s | 14.8% (12.8–18.3%) |
| Verified equivalent repair | 38.80 s | 32.89 s | 14.6% (12.7–18.5%) |
| Tokens including cached input | 154,426 | 132,343 | 14.5% (14.1–28.8%) |
| Correct after replay | 72/72 | 72/72 | Equal |

Arm columns show session medians. The paired statistic uses within-task ratios. Review was quicker to verified completion in 61 of 72 pairs and 23 of 24 task medians. D00 was slower by task median. The longest session was D09 with Review at 70.5 seconds in repetition two. No timeout, unauthorized change or incorrect repair remained after replay. Median shell calls fell from five to four. Some shell attempts failed in both arms. All agents successfully inspected the workspace. Median tokens excluding cached input rose from 17,824 to 18,605. The token result cannot establish monetary savings.

The original scorer accepted 33 control and 64 treatment proposals. It rejected 39 control and six treatment repairs that retained compatibility exports, plus two treatment repairs combining registry insertion with target repair. Its 67.5% apparent completion gain comes from charging the 120-second penalty to these valid patches. Disregard that estimate. Both analyses are preserved in the [session export](results/discovery/sessions.json) and [summary](results/discovery/summary.json).

MCP initialization took 1.19 seconds once. Median treatment preparation was 79 ms. At default settings the scanner identified 94 of 112 seeded causes. All 18 absent mappings required independent discovery. Of 54 import leads, 18 were direct stale imports and 36 were downstream symptoms of broken exports. Treat leads as related evidence, not separate defect counts.

After freezing the trial process, we added content-based reuse, helper-assertion handling and an optional require_public setting. The current MCP server reproduced every default trial report. A separate replay with the public-contract flag identified all 18 missing keys. This targeted follow-up is outside the timing comparison. On this SDK checkout the revised server scanned 7,382 files and 581 direct providers in 9.19 seconds, then 3.55 seconds on unchanged input. It returned two registry mismatches and 36 test leads requiring inspection. The registry contains exceptionhadling and sercurityheaders where the provider manifests spell exceptionhandling and securityheaders. These observations do not establish a whole-SDK speedup.

Use discovery for unfamiliar multi-package changes. Retain ordinary inspection for localized edits. Before default activation, independently replicate on diverse real changes with the equivalence rubric fixed in advance and include time through developer acceptance.
