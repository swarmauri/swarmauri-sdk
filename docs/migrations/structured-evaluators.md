# Moving program reviews to structured evaluators

Keep calling existing program evaluators with evaluate(program=program). The direct result stays a score/metadata tuple. The default pool accepts that tuple, a mapping containing score and optional metadata, or an IEvalResult. It snapshots registrations, consumes results in registration order and aggregates once. Legacy failures retain a zero contribution and appear in failed_evaluators. Inspect incomplete before using aggregate_score. Empty pools are incomplete.

Use an ICheck for one criterion. Use a composite to retain findings and make a decision across checks. A pool handles concurrency. Structured dispatch accepts a mapping of named evaluators and runs all of them against one subject.

```python
from pathlib import Path
from swarmauri_base.evaluators import CheckBase
from swarmauri_core.evaluator_results import (
    CheckResult, Evidence, Expectation, Observation,
)
from swarmauri_evaluatorpool_default import EvaluatorPool


class FileExists(CheckBase):
    def evaluate(self, subject, **kwargs):
        exists = subject.is_file()
        return CheckResult(
            Expectation("file", "present", "policy"),
            "pass" if exists else "fail",
            "file presence",
            Observation(str(exists), Evidence(str(subject), "v1", "stat", "observed")),
        )


pool = EvaluatorPool()
pool.initialize()
try:
    result = pool.evaluate_structured(Path("README.md"), {"file": FileExists()})
    print(result["file"].outcome)
finally:
    pool.shutdown()
```

Run this from the SDK root with the workspace default pool installed. The check prints `pass` when README.md exists. A mandatory exemption needs current observed or verified evidence. A stale or claimed exemption remains unresolved.

The schema adapter in swarmauri_base.evaluator_results.structured supports dump_json and validate_json through result_schema. Use as_program_result with the original program and a scoring function when a legacy consumer requires a numeric result. Unscored reports require an explicit scoring policy.

Use matching workspace builds of core, base and the review packages. The development version constraints alone do not guarantee that published core and base wheels have these new interfaces. Before publishing new consumers, advance the dependency floors to the releases containing these contracts.
