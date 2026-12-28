from swarmauri_evaluator_repository import RepositoryEvaluator
from swarmauri_evaluationrecords_default import EvaluationContext, SubjectRef

from swarmauri_evaluationrecords_default.subjects import RepositorySnapshot


ctx = EvaluationContext(SubjectRef("repo", "demo", "r1"), "files", "v1", "run")


def check(files, complete=True):
    return RepositoryEvaluator().evaluate(
        RepositorySnapshot(
            ctx, frozenset({"README"}), frozenset(files), complete
        )
    )


print(check(["README"]).verdict)
