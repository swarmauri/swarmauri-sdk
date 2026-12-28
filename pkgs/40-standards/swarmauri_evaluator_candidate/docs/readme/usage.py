from swarmauri_evaluator_candidate import CandidateEvaluator
from swarmauri_evaluationrecords_default import EvaluationContext, SubjectRef

from swarmauri_evaluationrecords_default.subjects import Candidate
from swarmauri_evaluationrecords_default import (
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


print(check("r0").verdict)
