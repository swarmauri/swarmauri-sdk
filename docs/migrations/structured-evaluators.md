# Moving program reviews to structured evaluators

Keep calling existing program evaluators with evaluate(program=program). The direct result stays a score/metadata tuple. The default pool accepts that tuple, a mapping containing score and optional metadata, or an IEvalResult. It snapshots registrations, consumes results in registration order and aggregates once. Legacy failures retain a zero contribution and appear in failed_evaluators. Inspect incomplete before using aggregate_score. Empty pools are incomplete.

Use an ICheck for one criterion. Use a composite to retain findings and make a decision across checks. A pool handles concurrency. Structured dispatch accepts a mapping of named evaluators and runs all of them against one subject.

```python
from pathlib import Path
from swarmauri_evaluator_package_readiness import PackageReview, PackageReadinessEvaluator
from swarmauri_evaluatorpool_default import EvaluatorPool

request = PackageReview(
    root=Path.cwd(),
    package="pkgs/40-standards/swarmauri_agent_missingness",
    public={"swarmauri.agents.MissingnessAgent": "swarmauri_agent_missingness:MissingnessAgent"},
    require_readme_check=True,
)
pool = EvaluatorPool()
pool.initialize()
try:
    review = pool.evaluate_structured(request, {"package": PackageReadinessEvaluator()})["package"]
    print(review.verdict, review.counts)
finally:
    pool.shutdown()
```

Expect indeterminate when validation reports are absent and no required checks fail. An inferred registration is advisory unless the caller supplies a public expectation. Use private only for documented exemptions. A static export check does not execute an installed module.

The schema adapter in swarmauri_base.evaluator_results.structured supports dump_json and validate_json through result_schema. Use as_program_result with the original program and a scoring function when a legacy consumer requires a numeric result. Unscored reports require an explicit scoring policy.

Existing DataCheck, PackageCheck, WorkCheck and MissingnessReport imports continue to work in swarmauri_agent_missingness. These are request and report models. Import DataEvaluationRequest, PackageEvaluationRequest and WorkEvaluationRequest from swarmauri_evaluator_missingness for direct use. MissingnessEvaluator.evaluate returns the original report. The agent delegates exec, aexec and inherited batch calls to an evaluator. Use evaluate_detailed for evidence origin, units and per-item changes.

Use matching workspace builds of core, base and the review packages. The development version constraints alone do not guarantee that published core and base wheels have these new interfaces. Before publishing new consumers, advance the dependency floors to the releases containing these contracts.
