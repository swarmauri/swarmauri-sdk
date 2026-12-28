from swarmauri_evaluator_candidate import CandidateEvaluator
from swarmauri_base.evaluator_results import EvaluationContext, SubjectRef

from swarmauri_base.evaluator_results.subjects import Candidate
from swarmauri_base.evaluator_results import (
    CheckResult,
    Expectation,
    EvaluationObservation as Observation,
    Evidence,
)


ctx = EvaluationContext(SubjectRef("repo", "demo", "r1"), "files", "v1", "run")


def check(revision):
    evidence = Evidence("tests", revision, "pytest", "verified")
    row = CheckResult(
        Expectation("api", "pass", "tests"),
        "pass",
        "tests",
        Observation("pass", evidence),
    )
    return CandidateEvaluator().evaluate(Candidate(ctx, (row,)))


print(check("r1").verdict)
