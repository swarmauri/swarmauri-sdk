from .IEvaluator import IEvaluator, Subject
from swarmauri_core.evaluator_results import ICheckResult


class ICheck(IEvaluator[Subject, ICheckResult]):
    """Typed specialization of the shared evaluation operation."""
