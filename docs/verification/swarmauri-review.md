# Repo Review verification

> Historical record. Commands under tools/review_bench refer to [the archived trial revision](https://github.com/swarmauri/swarmauri-sdk/tree/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench). See [the installed workloads](../benchmarks/README.md) for current verification.

Earlier trials used the Swarmauri Review name. Frozen results retain the original paths. The portable repository check and scoped confirmations were added after those trials.

**Experimental, local only.** Tested 2026-12-17. Final source checks were on the working tree based on master fc17b6c04. During the run a concurrent checkout stashed the earlier work from fxxx/browser-clients. Only the evaluation changes were reapplied to the current manifests and source files. The stash remains intact.

## Decision

The default pool defect is fixed for the supported legacy shapes. A real Program with a compliant abstract method now scores 1.0 directly, in the default pool and through async dispatch. The same test failed at 0.0 before the fix. New review tools can identify specific package gaps and separate a source observation from evidence that a test ran. The [paired experiment](#phase-7-paired-experiment) found a 15.1% slowdown on bounded SDK repairs at identical verified completion rates. Keep the tool opt-in.

## Verification by phase

| Phase | Observed evidence |
|---|---|
| 1. Pool | Regression reproduced, then corrected. Mixed tuple, mapping and result objects, explicit zero, invalid results, aggregation order and exceptions tested. Windows rejects the existing subprocess example because POSIX resource limits are required. It passed in Linux. |
| 2. Contracts | File check and composite produce equivalent direct and dispatched results. Nested mandatory failures, stale evidence, round-trip JSON and unscored conversion are covered. Legacy evaluator API retained. |
| 3. Agent | Original agent tests pass through the extracted evaluator. Rate comparisons cover unchanged percentages with shifted gaps, binary redundancy and matching historical profiles. |
| 4. Package review | Fixture removes and restores an explicit public mapping. Private and inferred registrations, stale evidence, missing registry, excluded package and path traversal are covered. |
| 5. Tools | Seven operations share the Python service. CLI and MCP return the same sample measurement. The installed stdio executable also answered an actual package review with 11 passes and two unknowns before fresh validation. |
| 6. Plugin | Codex CLI 0.178.0-alpha.5 installed, listed, removed and reinstalled version 0.1.0 in an isolated Windows profile. SDK Authoring remained enabled. Both validators and the six skill validators passed. Two independent skill exercises used the CLI and prompted better request examples and validation guidance. Linux verified the server and CLI, not the Codex host installation. No version-to-version upgrade or live automatic skill routing claim. |
| 7. Initial diagnostics | All 36 public diagnostic assertions matched. The 24 historical snapshots are unlabeled. They exercise extraction and abstention, not blind detection accuracy. See [raw diagnostics](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/diagnostics.json). |

## Windows package suites

Windows Python 3.13, isolated uv runs. Counts include applicable automatic license checks. No skipped or expected-failure case is counted as passed.

| Member | Passed | Other |
|---|---:|---|
| swarmauri_core | 54 | |
| swarmauri_base | 221 | 1 expected failure for custom logger injection |
| swarmauri_evaluatorpool_default | 31 | |
| swarmauri | 138 | 2 skipped, optional RustCrypto absent and distance alias removal deferred until 0.12 |
| swarmauri_evaluator_missingness | 29 | |
| swarmauri_agent_missingness | 35 | |
| swarmauri_evaluator_package_readiness | 24 | |
| swarmauri_toolkit_review | 34 | |
| Total | 566 | 2 skipped, 1 expected failure |

Six additional Windows compatibility suites passed 346 checks across abstract methods, Any usage, constant time, external imports, accessibility and the legacy result package.

All eight members passed Ruff formatting, lint and README checks. The repository index and PyPI policy tests passed 24 checks after correcting the same-layer dependency order. Built and checked 15 wheel and sdist pairs including support dependencies. A clean Python 3.12 Linux container installed the review wheels and MCP extra and passed 60 tests across the four review members and the existing subprocess evaluator. These counts overlap with Windows tests.

The Windows license gate flagged the optional MCP dependency chain at pywin32 312 with license metadata PSF when MCP was a required dependency. MCP is now an explicit transport extra and a test dependency. The base toolkit gate passes. This does not resolve the optional distribution metadata finding. Do not claim Windows extra license clearance. No registry publication or dependency version advancement occurred.

## Snapshot evidence

The trusted validator in [tools/review_bench](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/README.md) ran actual package pytest and README checks with before and after snapshot verification. All four members reached 13 passes for this profile. These runs used temporary host-pinned evidence files. The IDs below are content digests of the scoped inputs, not Git revisions or release approvals. Rerun the validator for current evidence.

| Member suffix | Test cases in evidence | Snapshot SHA-256 |
|---|---:|---|
| agent_missingness | 10 | 732c62b0c5b1502d865165729625e7afecd9dc1fee6e08bdb83d31a18c744be6 |
| evaluator_missingness | 5 | 1add8b66d2f4aaa81fba7a40a78bbad5d75558d8ac547f7663ecac0d134f6e0c |
| evaluator_package_readiness | 7 | 45062293ca2defa15d69ae0709fe062603a5205e95bb65cf6e7b997eea08e855 |
| toolkit_review | 8 | a111a878188977ebd327b7f58e98c0b3b211fd0d843c69bcd771de0e278fb067 |

## What the replay changed

The original policy blocked eight historical snapshots because an entry point lacked a matching facade mapping. A declaration alone did not establish the intended public contract. The revised policy records these as advisory unless the caller specifies a required public entry. The rerun left all 24 snapshots indeterminate because no fresh execution evidence existed. Eight retained advisory mapping findings. This is an explicit policy choice. Use public expectations to detect removed declarations.

## Phase 7 paired experiment

**Decision on 2026-12-17: keep Swarmauri Review advisory.** The tested CLI-assisted path added about a second to a six-second patch task. It missed both speed gates. Neither arm made an incorrect edit. Broader development acceleration remains unproven.

### Study

Two independent Codex reviewers agreed on all 36 challenge cases before the timed runs. They labeled 45 gaps and seven clean cases. The new cases were separate from the initial diagnostic runs. The software tasks used 24 reduced package contracts from the pinned checkout with controlled changes, including four clean controls. The other cases comprised six data profiles and six work-evidence decisions. The challenge set uses some of the same underlying defect types as the earlier exercises. It cannot establish generalization to unseen defect families.

The 144 ephemeral Codex sessions used the same task prompt, authoring guidance, permissions and 90-second budget. Each of 24 tasks ran three times per arm, with order randomized and balanced within each round. Review supplied a fresh CLI report and the review-package skill. This exercised the CLI fallback because unattended MCP calls required interactive approval. No Codex session could edit the checkout. The harness applied bounded field edits to isolated copies. A separate parser re-read the resulting Python and TOML files and verified every completed patch.

| Metric | Control | Review | Paired effect |
|---|---:|---:|---|
| Time to a correct proposed edit or justified no-change decision | 72 valid responses | 72 valid responses | 15.2% slower, 95% interval 11.3% to 23.1% slower |
| Verified completion, median session seconds | 6.04 | 6.88 | 15.1% slower, 95% interval 11.4% to 22.9% slower |
| Verified completions | 72/72 | 72/72 | No difference |
| Median total tokens including cached input | 25,548 | 25,817 | 1.05% more |
| Incorrect edits accepted | 0 | 0 | No difference |

Each percentage uses the median of the 24 within-task changes after taking each arm's three-run median. The session medians are descriptive. The intervals use 10,000 bootstrap samples of tasks. Related package templates limit independence. A single response supplied all edits, so the action and completion times differ mainly by local verification. The study does not measure first insight in an interactive debugging session.

Review was faster on one of 24 task medians. The median paired increase was 0.971 seconds. Review preparation took a median 0.954 seconds. Subtracting preparation left a median difference of −0.038 seconds. This decomposition motivates testing a warm process or a shared batch report. It does not predict a speedup from either. Review remained slower in both execution orders. Total token counts include cached inputs and do not measure billing.

### Findings and advisory pilot

- Static package findings matched 23 of 33 software issues with no spurious findings. Five consumer imports and five test assertions fell outside its scope. Three defective cases produced no static findings. The static report therefore has 69.7% recall against the broader repair objective. A clean static result alone cannot clear that objective.
- Codex with Review matched all 45 labeled issues and identified an exact correction or missing requirement among the first three returned items on all 29 nonempty cases. On the timed subset the control arm also found every required correction. These small-sample results show a ceiling effect. The top-three score is a field-level proxy, not a blind human usefulness judgment.
- On the six data cases, ranking deteriorated fields by distance plus Jensen–Shannon divergence yielded the same order as ranking by raw increases. Only one case had multiple regressions. No incremental ranking benefit was demonstrated.
- Two Codex reviewers checked ten consecutive members each, covering the first 20 standards members in workspace order. They judged all 20 static decisions useful with no critical false clearances. Eighteen supported keeping the existing wiring. Two flagged absent facade mappings for EvaluatorPool and EvalResult despite a ready static verdict. Confirm the intended public contract before adding mappings. This was an agent-reviewed source pilot. It did not track 20 human PRs, subsequent rework or live adoption.

### Scope of the decision

The experiment is complete for the stated bounded tasks. It did not satisfy the original speed gates of 20% to first action and 15% to completion. Do not enable per-task review by default. A follow-up should test multi-package discovery where agents must find the relevant files, with a fresh workload and a persistent server versus ordinary Codex. Keep runtime verification and consumer checks independent of the static verdict.

See the [protocol](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/TRIAL.md), [frozen design](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/results/design.json), [summary](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/results/summary.json), [session timings](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/results/sessions.csv), [per-task timings](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/results/tasks.csv) and [reviewer decisions](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/results/pilot.json).

## Persistent MCP discovery follow-up

The [paired rollout trial](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/DISCOVERY.md) measured 144 fresh Codex sessions on 24 larger workspaces. Both arms completed every task after equivalent-patch verification. Review reduced time to first correct proposal by 14.8% and verified completion by 14.6%. Both estimates fall below the planned thresholds. Keep discovery opt-in for multi-package rollout work. The protocol distinguishes the original grading, equivalence replay, subsequent scanner improvements and live SDK scan.

## Historical SDK integration follow-up

The [frozen-rubric trial](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/HISTORY.md) passed both speed gates across 144 sessions. Time to first correct proposal fell 29.4% and verified completion fell 29.6%. Both arms completed 72 of 72 tasks correctly. Review sped up facade registration while slowing import and dependency repairs. Scanner recall was 55.7% and top-three coverage was 57.1%. Keep general activation experimental and favor explicit first-class rollout checks.

## Migration and dependency evaluators

The [coverage-routed integration experiment](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/INTEGRATION.md) recovered all 81 required changes on 24 fresh historical scopes. First-action and completion time fell 16.09% and 16.14%, respectively. Two Review responses lacked successful shell inspection and failed the frozen verification requirement. Keep activation opt-in. The new focused review_scope requests and process-lifetime repository index are documented in the [plugin guide](../../pkgs/60-plugins/swarmauri_plugin_repo_review/swarmauri_plugin_repo_review/repo-review/README.md).

## Focused verification

The [focused verification report](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/FOCUSED.md) preserves both full trials. The first-use guide missed both speed targets. After a separate six-task diagnostic, the single-search guide passed all measured thresholds on the same 24 scopes with new sessions. Both arms achieved 72/72 verified completions, and the repeat reduced first-action and completion times by 39.6%. Use selectively pending replication on independent work.
