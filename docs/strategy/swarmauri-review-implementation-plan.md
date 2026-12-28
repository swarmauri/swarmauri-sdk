# Swarmauri Review implementation plan

> Historical record. Commands under tools/review_bench refer to [the archived trial revision](https://github.com/swarmauri/swarmauri-sdk/tree/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench). See [the installed workloads](../benchmarks/README.md) for current verification.

Proposed for `swarmauri/swarmauri-sdk` on 2026-12-17. The inspected checkout was at `6a788f1d7` with local changes, including the unpublished missingness agent. This is a design and validation plan. Only the baseline experiment below has run.

## Outcome and scope

Call the Codex plugin **Swarmauri Review** (`swarmauri-review`). The name describes what a developer asks Codex to do. Keep the SDK terms evaluator, check and missingness. The previous plugin name was a proposal and has no entry in this checkout's marketplace.

The first user question is “Which of these changes can I accept, what is blocking the others, and what evidence would change that decision?” Start with SDK package changes, then expand to migration reviews and agent task completion. Preserve the existing data workflow. Defer broad product scoring, autonomous publishing, new orchestration services and model-based judging until we have evidence for them.

Deliver one end-to-end review before broadening the catalog. A developer gives a base revision, working tree and acceptance criteria. Codex identifies affected packages, shows regressions separately from existing issues, gives the next verification or repair step, and rechecks the same criteria after a fix. An incomplete observation cannot clear a release blocker.

## Baseline and first regression

I ran the checkout's real `Program`, `AbstractMethodsEvaluator` and default `EvaluatorPool` under Python 3.12 with this in-memory file.

```python
from abc import ABC, abstractmethod

class A(ABC):
    @abstractmethod
    def x(self): ...
```

Direct evaluation gave 1.0. Registering that evaluator as `abstract` in an initialized pool and evaluating the same program gave 0.0 with `'tuple' object has no attribute 'get'` in evaluator metadata. The pool caught the failure and used zero. This is a reproducible integration defect. It does not establish the frequency of defects across the SDK.

| Inspected source under pkgs | Design consequence |
|---|---|
| `10-interfaces/swarmauri_core/swarmauri_core/evaluators/IEvaluate.py` and `20-bases/swarmauri_base/swarmauri_base/evaluators/EvaluatorBase.py` | The contract returns a fitness tuple and the base enforces IProgram. Preserve direct callers and the reset hook. |
| `evaluator_results/IEvalResult.py` and `evaluator_results/EvalResultBase.py` in those same roots | Both bind results to programs and numerical scores. General results need a subject reference and optional scores. |
| `evaluator_pools/IEvaluatorPool.py` and `evaluator_pools/EvaluatorPoolBase.py` | Dispatch accepts IEvalResult or assumes a mapping. It aggregates twice and collects in completion order. Check custom aggregation order and error behavior. |
| `40-standards/swarmauri_evaluatorpool_accessibility` | Single-program and sequence calls take different paths. Preserve both and the readability scale conversions. |
| `programs/IProgram.py` and `40-standards/swarmauri_program_default` | The default Program exposes get_source_files. IProgram does not promise that method. Declare the narrower source capability only where needed. |
| `40-standards/swarmauri_agent_missingness/swarmauri_agent_missingness/MissingnessAgent.py` | Three input models, observation, scoring and reporting live together. Work observations are caller claims. File presence and declared targets do not prove correct behavior. |

## Contract decisions

1. **One evaluator hierarchy.** Add a generic `IEvaluator[Subject, Result]` in the existing evaluators namespace. Its operation is `evaluate(subject, **kwargs) -> Result`. Keep `IEvaluate` as the program/tuple specialization with its current signature and reset behavior. Test signature compatibility, including keyword `program=`, before changing inheritance. Where a legacy implementation returns a mapping, wrap it explicitly. Publish one structured API for new consumers.
2. **A check evaluates one criterion.** `ICheck[Subject]` specializes the same generic contract with `CheckResult`. A criterion can require several observations. An evaluator may compose checks and other evaluators. Keep checks in the evaluator discovery namespace. A pool schedules work. A composite owns aggregation and readiness rules. A decision provider or skill selects actions. Keep mutations outside evaluators.
3. **Separate facts from judgments.** An observation records a value and source. A check compares it to an expectation. A finding describes the gap and points to evidence. A missing file, a malformed file and an unreadable file produce distinct outcomes. Never accept a caller's “tests passed” as independent proof.
4. **Keep the core small.** Core owns contracts and dependency-light value types. Base owns component integration, timing, normalization and serialization. Concrete packages own evidence collection and interpretation. Agent, CLI and MCP adapters import the same evaluation service. No pandas, filesystem traversal, Codex or MCP dependencies in core.

### Version 1 result schema

| Record | Required semantics |
|---|---|
| SubjectRef and EvaluationContext | Subject kind, stable ID, revision or content digest including uncommitted inputs, scope, policy version, evaluator versions, run ID and optional baseline ID. Keep file paths repository-relative. |
| Expectation | Stable criterion ID and version, applicability, expected value, severity, source reference, authority and rationale. Only applicable explicit requirements or adopted policy can block. Peer patterns remain suggestions. |
| Observation and Evidence | Observed value, collection method, source location or test ID, revision, timestamp, digest and verification level. Record unavailable or stale evidence explicitly. Redact source excerpts by default. |
| CheckResult | One criterion, subject, outcome, reason code, evidence references and optional findings. Outcomes are pass, fail, partial, unknown, blocked, skipped, not_applicable and error. |
| Finding | Stable key from subject, criterion and affected item, classification, severity, expected and observed values, evidence IDs, remediation hint and recheck instruction. Keep line numbers and run IDs out of the key. |
| EvaluationResult | Schema version, context, children, findings, counts, coverage, named measurements and comparisons with units and direction. Score is optional and carries a scale. Preserve raw component results. Separate evaluator errors from subject failures. |

For each applicable criterion track confirmed present, confirmed missing, invalid and unresolved observations separately. Unknown, blocked, skipped, stale and error outcomes remain visible in coverage. Exclude justified non-applicable criteria with a recorded reason. Split partial observations into explicit atomic items when possible. Otherwise report partial separately. A required failure blocks acceptance. Unverified required work leaves the decision indeterminate. No applicable checks yields no verdict. Never average away a required failure.

## Delivery sequence

Each numbered change is a reviewable PR in the SDK repository. Land tests with the behavior they cover. PR 1 can ship independently. Prepare labeled cases for PR 7 alongside PR 1, freeze the holdout before tuning, and run the first end-to-end trial after PR 5.

### PR 1 — Repair current evaluator interoperability

- Add `tests/unit/test_evaluator_interoperability.py` to `swarmauri_evaluatorpool_default`. Use development-only dependencies on the default program and abstract-method evaluator. Reproduce the example above before fixing the dispatcher.
- Normalize tuple, mapping and IEvalResult outputs in `swarmauri_base/evaluator_pools/EvaluatorPoolBase.py` using a tested helper. Validate shape, finite score and metadata. Preserve a legitimate zero. Reject malformed results with a diagnostic. Keep legacy error score behavior only on the compatibility path, explicitly flag incomplete aggregates and surface the affected evaluator.
- Compute each aggregate once in registration order. Snapshot registrations before dispatch. Verify serial, async, empty pool, duplicate names, mixed results, exception, shutdown and custom noncommutative aggregation. Check that accessibility weighting stays associated with the right evaluator.
- Exercise the existing `swarmauri_evaluator_{abstractmethods,anyusage,constanttime,externalimports,subprocess}`, `swarmauri_evaluatorpool_{default,accessibility}` and `swarmauri_evaluatorresult_evalresult` members. Use trusted test fixtures for subprocess behavior. Record any pre-existing failures separately.

**Exit** Direct, pooled and async scores agree on known good and bad fixtures. The reproduced case scores 1.0 on all paths. No valid result becomes an error or an implicit zero.

### PR 2 — Generalize contracts and specialize checks

- In `swarmauri_core/evaluators/` add `IEvaluator.py`, `ICheck.py` and `ICompositeEvaluator.py`. Add typed records in `swarmauri_core/evaluator_results/` and expose public imports. Keep `IEvalResult.program` and existing program APIs intact. Define a source-file protocol for evaluators that read source.
- In `swarmauri_base/evaluators/` add `StructuredEvaluatorBase.py`, `CheckBase.py` and `CompositeEvaluatorBase.py`. Share execution instrumentation with the existing base. Put the legacy adapter and schema conversion in `swarmauri_base/evaluator_results/`. Preserve the original program object only for in-process legacy callers. Refuse lossy conversion of unscored results unless an explicit scoring policy exists.
- Add structured dispatch to the existing pool family with a separate typed method and shared scheduling implementation. Avoid adding abstract methods that break third-party subclasses. Keep the existing program batch API. Test external subclasses, imports, JSON schema round trips, nested failures, optional scores, deterministic ordering and parallel isolation.
- Verify `swarmauri/interface_registry.py` and `plugin_citizenship_registry.py` under `pkgs/80-facades/swarmauri`. Test installed entry-point loading for both legacy evaluators and specialized checks. Avoid changing unrelated namespaces.

**Exit** A single file check and a two-check composite run directly and through structured dispatch. A failed mandatory criterion blocks an otherwise high-scoring composite. All PR 1 tests still pass.

### PR 3 — Extract missingness and preserve the agent

- Create `pkgs/40-standards/swarmauri_evaluator_missingness`. Move data, work and package request models, pure observation functions, gap identification and comparison into this member. Export `DataEvaluationRequest`, `WorkEvaluationRequest` and `PackageEvaluationRequest`. Maintain imports, construction, serialization and behavior of `DataCheck`, `WorkCheck`, `PackageCheck`, `Gap` and `MissingnessReport` from the agent. Use wrappers if aliases change public schemas.
- Make `MissingnessAgent.py` delegate to an injected evaluator with a deterministic default. Retain `exec`, `aexec`, `batch` and `abatch`. Keep the legacy report and add an explicit detailed result path. Keep execution state local to each call. No model credentials required.
- Reuse `swarmauri_measurement_missingness`, `swarmauri_metric_euclidean` and `swarmauri_divergence_kl`. Inject compatible providers and declare input shape, scale and units. Keep the current per-item Jensen–Shannon calculation local initially. Promote it to a standalone divergence only when the mathematical contract and independent consumer justify it.
- Retain strict baseline matching for legacy calls. For repository comparisons report added, removed and changed criteria separately. Compare only aligned items under matching policy versions and flag scope changes. Report newly missing and recovered items before magnitude. Never infer improvement from distance alone.

**Numerical acceptance** Preserve all ten existing agent tests. Add golden examples for nulls, absent fields, empty scopes, row positions, duplicate labels, unsupported baselines and mixed batches. Confirm equal profiles give zero, a full binary flip gives ln(2) nats, and swapping two opposite gaps gives Euclidean distance √2 with unchanged 50% missingness. For binary items against full coverage, normalized JS equals the missing fraction. Suppress redundant rankings. Show the denominator and unresolved count alongside every rate.

### PR 4 — Build the first repository review

Create `pkgs/40-standards/swarmauri_evaluator_package_readiness` with an SDK policy profile, repository inventory, checks and a composite. Keep reusable package checks independent of repository-specific policy. Derive requirements from the applicable guide, manifests and declared scope. Version the profile. Establish the expected package set independently of workspace membership so missing members can be found.

| Check | Evidence and decision boundary |
|---|---|
| Package files and manifest | Parse pyproject.toml and inspect required files. Separate absent, invalid and inaccessible. Report exceptions against applicable policy. |
| Workspace and index | Compare package identity, membership, source mapping and index.toml. Check intentional exclusions before raising a finding. |
| Entry point and public export | Compare group, target, export and expected facade mapping. Static resolution can be unknown for dynamic exports. Only isolated installed-import evidence proves loadability. |
| Tests and examples | Distinguish test presence, collection, execution, failure and skip. Bind test reports and README validation to the reviewed snapshot and scope. |
| Work acceptance | Link each requirement to implementation and evidence. Clearly label user claims, observed artifacts and inferred opportunities. |

First demonstration: remove the registration of an otherwise working agent in an isolated fixture. The import still succeeds. The review must identify the one missing mapping, cite the exact manifest and registry, explain discoverability impact and recommend the focused registry test. Repair it, rerun, and prove closure. A control fixture with an intentionally private component must produce no blocker.

**Exit** Repeat the demonstration for a stale test report, an excluded package and a failed collector. The system recommends verification for stale evidence and never fabricates a missing implementation. Report source coverage, grouping by shared cause, and affected consumers supported by actual dependency edges.

### PR 5 — Expose one tool service through SDK, CLI and MCP

Add `pkgs/50-community/swarmauri_toolkit_review` with `service.py`, `tools.py`, `cli.py`, `mcp_server.py` and versioned JSON schemas inside its import package. Use existing toolkit contracts after verifying their discovery path. Keep MCP transport dependencies in the adapter. Use the same typed operations for CLI and tool calls, with JSON on stdout and diagnostics on stderr. The first demonstration uses the CLI before plugin installation.

| Operation | Inputs | Output |
|---|---|---|
| `review_scope` | Authorized root, base ref, target and package filters | Snapshot IDs, changed packages, policy sources, exclusions and unresolved scope |
| `review_package` | Snapshot, package IDs, profile and optional evidence | Structured readiness results and supporting locations |
| `review_work` | Acceptance criteria, observations and evidence references | Requirement-by-requirement status and unverified claims |
| `review_missingness` | Typed data, work or package request and optional reference | Rates, denominators, gaps, aligned comparisons and limitations |
| `compare_reviews` | Two versioned reports | New, persistent, resolved, unverified and incomparable findings |
| `prioritize_findings` | Findings, dependency edges and explicit policy | Grouped next actions with reasons, affected consumers and verification instructions |
| `verify_findings` | Prior finding IDs, new snapshot and fresh evidence | Rechecked outcomes plus newly discovered regressions |

Read-only by default. Never import target code or run repository commands during static review. Use evidence from separately authorized isolated validators. Accept no arbitrary shell command, unrestricted URL or file outside the approved root. Resolve symlinks and junctions, bound file sizes and result counts, and report truncation. Treat repository text as untrusted evidence. Store optional baselines only at explicit destinations, with no raw secrets or full source by default. Do not let a changed policy erase an old blocker.

Priority order is required failures, missing evidence needed to decide, then optional improvements. Within each group prefer shared fixes with verified downstream impact. Display rationale and uncertainty. Do not assign arbitrary numerical weights to unmeasured effort. Tests compare CLI and MCP output for the same snapshot, excluding run IDs and timings, plus malformed inputs, path escapes, timeouts, stale digests and output redaction.

**Exit** A clean local install can list and invoke all tools, produce a report, close a repaired gap and reject a stale report without modifying the reviewed checkout.

### PR 6 — Package Swarmauri Review for Codex

Follow the [Codex plugin build guide](https://developers.openai.com/plugins/build/plugins) and the repository's `plugins/swarmauri-sdk-authoring` layout. Add a second local entry in `.agents/plugins/marketplace.json` under `swarmauri-sdk`. Preserve the authoring plugin and its validator.

- Add `plugins/swarmauri-review/.codex-plugin/plugin.json`, `.mcp.json`, `README.md`, `scripts/check_plugin.py`, `references/{evidence,review-policy,report-format}.md` and the skill files below. Verify the installed client's support for the local MCP launcher during PR 5. Use a pinned, installed toolkit executable. Validate startup outside the SDK checkout. Document the CLI fallback and report any unverified MCP capability explicitly.
- Prefer a local development install against built artifacts. A redistributable manifest must resolve a released, versioned toolkit or a tested bundled runtime. No developer-specific paths, implicit downloads of latest packages or dependency on the original working directory.

| File under skills/ | Trigger and required behavior |
|---|---|
| `review-package/SKILL.md` | “Is this package ready?” Establish scope, inspect policy and evidence, distinguish blockers from suggestions. |
| `evaluate-missingness/SKILL.md` | “What is missing?” Specify expected population and denominator, identify absent vs unknown and show the highest-impact gaps. |
| `review-agent-work/SKILL.md` | “Did the agent finish?” Reconstruct explicit requirements from the request, independently check evidence and surface unsupported claims. |
| `compare-revisions/SKILL.md` | “What regressed?” Align scopes, separate pre-existing debt, additions and removals, and identify what changed the decision. |
| `prioritize-fixes/SKILL.md` | “What should we do next?” Group shared causes, identify dependencies and propose the smallest useful action and recheck. |
| `verify-remediation/SKILL.md` | “Is this fixed?” Repeat the original checks against the new snapshot and require fresh evidence before closing findings. |

Every skill begins with the developer's decision and ends with the verdict, top finding, evidence, next action, verification and remaining unknowns. Offer the full report separately. When implementation is requested, hand the repair to existing authoring skills and independently recheck. A review request alone makes no edits.

**Exit** Validate manifest paths, unique tool and skill IDs, links, schemas, launcher and both marketplace entries. Install into an isolated Codex profile, inspect tool discovery and run prompts for every skill plus negative controls. Test on Windows and Linux. Confirm restart, upgrade and removal leave the authoring plugin usable. Record actual client versions, trace IDs and failures.

### PR 7 — Establish empirical acceptance

Put the protocol, fixture builder, scorer and anonymized results format in `tools/review_bench/`. Put the public methodology and results in `docs/verification/swarmauri-review.md`. Keep held-out labels outside the evaluated checkout. CI runs reproducible fixture tests through existing test commands. Conduct human and Codex trials separately. Pre-register the following proposed thresholds before measuring.

**Validity.** Build 60 labeled cases spanning package registration, workspace/index, behavioral evidence, partial migrations, agent task completion and data drift. Each category has four seeded defects, four real historical snapshots and two clean or intentionally exempt controls. Include the pool regression as a public development case, never as a hidden success. Pin revisions, policy, expected decision, acceptable next actions, evidence locations and severity. Two reviewers label independently, resolve conflicts and document ambiguous cases. Split by package family and defect lineage into 24 development and 36 held-out cases with every category represented. Freeze the split and scorer. If a category lacks trustworthy history, disclose the shortfall and defer its success claim.

**Meaning.** Score findings by subject, criterion and affected item, counting duplicates once and reporting duplicate noise separately. A correct action must cite reproducible evidence and address the cause. A reviewer blind to the treatment scores whether the top three actions contain a useful next step. Count unknowns on known defects as misses. Measure justified abstention on unavailable evidence separately. Record all clean-case false blockers and incorrect clearances.

**Utility.** Select 24 development tasks from held-out software cases before running the evaluation. Compare ordinary Codex with the existing SDK authoring plugin against the same setup plus Swarmauri Review. Keep model, reasoning budget, permissions, task text, checkout, environment and timeout fixed. Randomize order, use independent fresh sessions, and prevent shared report caches. Run each pair three times. This yields 144 sessions and 24 independent task groups. Record time to first correct actionable finding, time to independently verified completion, tools and tokens, incorrect edits and reviewer intervention. A timeout or incomplete repair counts as a failure and consumes the full time budget. For clean cases the correct decision is to leave the code unchanged.

| Proposed acceptance gate | Required evidence |
|---|---|
| Correctness | All deterministic contract and compatibility fixtures pass. No critical false clearances or false blockers on clean controls. Report exact counts. |
| Detection | At least 95% precision and 90% recall for required gaps on held-out cases. Report per-category counts and uncertainty, including skipped and failed evaluations. |
| Decision quality | A useful action appears in the top three on at least 85% of actionable cases. Every blocking finding has a reproducible evidence reference. |
| Speed | At least 20% median paired reduction in time to first correct action and 15% to verified completion. Require a positive lower 95% bootstrap bound for both improvements, resampling tasks rather than repeated sessions. |
| Safety and cost | No unauthorized changes, no lower observed completion rate, no increase in incorrect edits, and median token use at most 15% above control. Report outliers and all failures. |

Compute paired time reductions from per-task medians as (control minus treatment) divided by control. Publish raw counts and intervals alongside summaries. Check a simple rules-only ranking against the same workflow with metrics and divergences. Keep mathematical signals in default recommendations only if they improve held-out decisions or time without harming safety. Otherwise expose them as diagnostics.

**Live pilot.** After offline acceptance, run on 20 consecutive eligible SDK reviews in advisory mode. Record accepted actions, dismissed findings with reasons, missed blockers, elapsed review time and whether a claimed fix survived independent rechecking. Require at least 16 reviews with a reviewer-confirmed useful decision, zero critical false clearances and no unauthorized changes before recommending default use. Include clean reviews and report the selection criteria. This pilot measures adoption and failure modes. Use the paired trial for speed claims.

**Failure policy.** A missed gate or inconclusive timing result keeps the plugin experimental. Publish the failure breakdown, adjust on development cases and use a fresh holdout for a new claim. Do not change thresholds after seeing results. Do not generalize beyond the workloads tested.

## Integration, releases and rollback

- Before implementation, re-inventory the active branch, local changes, applicable instructions and package manifests. Preserve unrelated work. Confirm the local agent, workspace records and facade wiring are included in the implementation branch. Avoid relying on unrelated local orchestration changes.
- Update `pkgs/pyproject.toml`, `index.toml`, package manifests, public exports, entry points and facade tests as each member lands. Follow the package guide, Python 3.11–3.15 metadata, local readme-standards 0.1.6 pin, branding, executable examples and explicit unit marks. Test installed wheels and source distributions in clean environments. Separate source-only success from released dependency compatibility.
- From `pkgs/`, run the following for every changed member, including the facade if touched. Also run existing index, license, README and discovery tests. Keep assertions in repository tests. Record skipped jobs and their actual conditions.

```sh
uv run --directory <member> --package <name> ruff format .
uv run --directory <member> --package <name> ruff check . --fix
uv run --package <name> --directory <member> pytest
```

- From the repository root, render and check each changed package using the commands in CONTRIBUTING.md. Run the existing authoring plugin validator and the new review validator. Add a migration guide at `docs/migrations/structured-evaluators.md` with tuple, mapping, result object and agent examples.
- For a separately authorized release, publish changed core and base first, then affected legacy providers and pools, new evaluators, refactored agent, toolkit and finally the plugin marketplace version. Resolve exact versions and dependency order from the final manifests. Verify each wheel and sdist before advancing. Skip unchanged distributions. No new deployment service, GitHub workflow dispatch or publication is required to produce the plan.
- Roll back the plugin by disabling its entry or pinning the previous working toolkit. Keep schema readers versioned and reject incompatible reports explicitly. Revert the new agent delegation independently if parity fails. Retain the pool bug fix. Retire legacy APIs only through a separately reviewed compatibility release backed by a consumer inventory.

**First milestone** Merge the pool regression fix and demonstrate that a missing facade registration can be identified, repaired and independently verified without flagging an intentionally private component. Spend the next development cycle on the failure mode that costs reviewers the most time in that exercise.
