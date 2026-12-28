from .IEvaluator import IEvaluator, Subject
from swarmauri_core.evaluator_results import IEvaluationResult


class ICompositeEvaluator(IEvaluator[Subject, IEvaluationResult]):
    """Typed specialization of the shared evaluation operation."""
