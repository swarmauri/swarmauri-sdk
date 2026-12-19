# Multidimensional evaluation

Use a stable list of expectations to answer three questions. Which capabilities failed? Which failures are new? Where has the same check previously passed with verified evidence?

## Run the example

Use Python 3.11 through 3.15 and uv from the SDK checkout. All packages depend on the matching local SDK contracts. The example uses illustrative observations, requires no credentials and performs no project edits.

```powershell
Set-Location pkgs
uv run --package swarmauri_evaluator_composite python ../docs/benchmarks/quality_example.py
```

The [example](benchmarks/quality_example.py) models three revisions. The first two each lack one of two required artifacts. The second gains the guide and loses registration. Its missingness remains 0.5. The trajectory identifies both changes and points to the first revision as a candidate source for registration. The third revision satisfies both criteria and becomes the sole nondominated profile.

## Supply the evidence

Define each applicable expectation before observing results. Use a stable ID per capability and dimension. Record its source, version, authority and whether failure is mandatory. Bind evidence to the subject revision with its location, method and level. Keep the reference population and policy version fixed across a comparison. Update the policy ID when the decision rules change.

Each new dimension has a standalone `swarmauri_measurement_<dimension>` provider and a matching `swarmauri_evaluator_<dimension>`. The composite package adapts the existing MissingnessEvaluator work checklist to presence flags. Existing data and package requests remain available through their original evaluator.

| Dimension | Values for one Criterion | Raw rate |
| --- | --- | --- |
| missingness | `(present,)` | absent |
| correctness | `(actual, expected)` | equal outputs |
| consistency | `(left, right)` | matching representations |
| conformance | `(compliant,)` | satisfied rules |
| coverage | `(exercised,)` | exercised units |
| freshness | `(age_seconds, maximum_seconds)` | within the inclusive age limit |
| redundancy | `(duplicate, intentional)` | unintended duplicate occurrences |
| drift | `(current, baseline)` | unequal values |
| verifiability | `(reproduced, independent)` | independently reproduced claims |

Equality uses Python equality on supplied values. Normalize units and representations first. For drift, use a fixed approved baseline and record its ID. Intentional changes can be advisory. Choose one canonical occurrence before classifying duplicates. Supply booleans for flags. Unknown observations have `values=None`. A tuple containing a null can represent an actual evaluated value.

For a standalone measurement, call `CorrectnessMeasurement().evaluate([(42, 42), (41, 42)])` after importing the class from `swarmauri_measurement_correctness`. It returns 0.5. Empty populations are rejected. For a single dimension evaluator, use `CorrectnessEvaluator().evaluate(assessment)` from `swarmauri_evaluator_correctness`. See each package README for executable examples.

## Interpret the verdict

The composite dispatches dimensions present in the assessment using the structured evaluator pool. Pass an initialized pool with `pool=pool` to reuse workers and shut it down when finished. Without that argument the composite owns the pool for one call. Invalid evaluator inputs raise an exception. A failed evaluation is never a clean result.

- The caller establishes the population and validates the evidence. The evaluator does not run the cited tests or authenticate supplied evidence levels. An omitted criterion is invisible. Include it explicitly with unknown evidence.
- Observed or verified evidence must match the revision and include both method and location. Claimed, unavailable and stale evidence remains unknown. Applicability exclusions leave the denominator.
- Raw rates use known observations. Report coverage measures the fraction of applicable checks with usable evidence. The coverage dimension measures exercised units in the subject. An unknown mandatory check prevents readiness. A confirmed mandatory failure blocks it. A scope without mandatory checks or gates is inapplicable for a release verdict.
- All normalized quality coordinates represent the fraction passing. `Profile.vector()` returns None for incomplete dimensions. `Profile.deficits()` reverses quality. Raw missingness, redundancy and drift increase with adverse events.
- Use `CompositeEvaluator(thresholds={"coverage": 0.9}, weights={"coverage": 1, "correctness": 2})` to require coverage quality of 90 percent with complete evidence and calculate a separate weighted score. Mark individual checks optional when only the threshold is mandatory. Weights never override a verdict. Avoid weighting correlated checks twice.

## Compare and reconcile

Build profiles with `Profile.from_result(report)`. Supply them to `Archive` for alternatives or `Trajectory` in chronological order for revisions of one subject. These collections are in memory. Preserve the structured reports externally if they must survive a process restart.

- `matrix()` retains per-capability pass indicators. `profile.compare(after)` compares aligned known coordinates and lists improvements, regressions, persistent failures, disputed coordinates and unknowns. Incompatible subject kinds, policies, scopes, baselines, versions, expectations and applicability masks are rejected.
- Hamming counts changed outcomes. Jaccard divides this count by the union of failing coordinates. The existing missingness evaluator supplies Euclidean distance and average Jensen–Shannon divergence in nats over binary failure indicators. For k changes among n known pairs these last two values are sqrt(k) and k ln(2) / n. They add no independent signal for binary checks. Direction comes from the named changes.
- `frontier()` compares complete profiles by capability. Pass `by_dimension=True` to compare aggregate quality instead. Blocked candidates can have unique strengths. `rank(["correctness", "coverage"])` orders only fully observed ready candidates lexicographically.
- `bounds()` returns the best and worst componentwise outcomes. An unknown stays unresolved unless a known observation establishes that extreme. The combined optimum can be infeasible.
- `reconcile(target)` selects verified positive references for confirmed failures by greedy weighted set cover. Optional costs are positive numbers keyed by subject ID and revision pairs. References include source evidence. The algorithm provides a candidate plan without guaranteeing minimum cost or compatibility. Unknowns require investigation. Adapt the relevant changes and evaluate a fresh revision.
- `profile.actions()` puts mandatory failures before evidence requests and advisory findings. `trajectory.transitions()` compares successive revisions. Comparisons reveal changes in outcomes, so two different wrong outputs both count as failures.

## Repo Review

Use [the comparison skill](../pkgs/60-plugins/swarmauri_plugin_repo_review/swarmauri_plugin_repo_review/repo-review/skills/compare-revisions/SKILL.md) or send a request from the [quality guide](../pkgs/60-plugins/swarmauri_plugin_repo_review/swarmauri_plugin_repo_review/repo-review/references/quality.md) to the local `evaluate_quality` operation. From the SDK checkout run `uv run --directory pkgs --package swarmauri_toolkit_review swarmauri-review evaluate_quality --schema` to inspect the CLI request. The same operation runs over MCP. The target is the last snapshot. The tool never applies suggested edits.



## Reconcile independent experiments

Use `Experiment` to describe an evaluated variant of the same subject at a fixed baseline. Declare canonical read and write resource IDs, including shared dependencies. Each candidate must have a distinct revision from the baseline and current evidence. A wave excludes any candidate that loses a passing check, drops coverage, introduces an unknown or claims a gain without verification.

```python
from swarmauri_evaluator_composite import Experiment, plan_wave

def choose(baseline, variants, priorities):
    trials = [
        Experiment(name, baseline.identity, profile, frozenset(writes),
                   reads=frozenset(reads), cost=cost)
        for name, profile, writes, reads, cost in variants
    ]
    return plan_wave(baseline, trials, values=priorities, workers=4)
```

Supply nonnegative integer values by criterion ID, for example `{"consistency:version": 5}`. Unlisted gains earn zero. Express costs in the same units. The planner maximizes total value of distinct verified improvements minus costs, with an empty wave worth zero. It breaks ties by shorter maximum duration, fewer total tokens and fewer experiments. Declare both sides of shared resource conflicts. Unmodeled interactions still require verification.

The solver is exact for one wave. Independent disjoint improvements with equal durations and zero tokens use sorting. General cases enumerate up to 250,000 subsets and reject larger searches. Multi-round schedules may be globally suboptimal when dependencies or payoffs change. After selecting a wave, construct the combined candidate in isolation and freshly evaluate it. Use `new_baseline = wave.accept(combined_profile)` before retaining the revision. Rebase remaining variants. Stop when requirements pass or no beneficial wave exists. Preserve rejected results separately.

The planner starts with a zero total token budget. It rejects reservations above 1,000 tokens per session and respects the caller's aggregate token budget. It never starts a model. An external executor must independently enforce the entire session cap including input, output, cached context and tool turns. If it cannot, stay local.

The [artifact replay](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/reconcile_edims.py) evaluates the existing release snapshots without invoking models. It assigns one demonstration point per known repair and protects the distribution version. [Timing and schedule](https://github.com/swarmauri/swarmauri-sdk/blob/ef8c9be8eca3a156e4d05be3af5ba6f10b2104ec/tools/review_bench/results/live/edims.json) include four alternating pairs. Timing excludes prior builds, module import, implementation and agent costs. All 23 groups are independent with one variant per group. Four workers need at least six waves, and the measured schedule meets that bound. The replay does not estimate business value.
