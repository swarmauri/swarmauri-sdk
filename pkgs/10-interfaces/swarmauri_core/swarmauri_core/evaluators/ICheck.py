from .IEvaluator import IEvaluator, Subject
from swarmauri_core.evaluator_results.structured import CheckResult


class ICheck(IEvaluator[Subject, CheckResult]):
    """Typed specialization of the shared evaluation operation."""
