from .IEvaluator import IEvaluator, Subject
from swarmauri_core.evaluator_results.structured import EvaluationResult


class ICompositeEvaluator(IEvaluator[Subject, EvaluationResult]):
    """Typed specialization of the shared evaluation operation."""
