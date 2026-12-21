from swarmauri_core.evaluators import IEvaluator
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class StructuredEvaluatorBase(ComponentBase, IEvaluator):
    """Shared SDK identity for typed evaluations."""

    resource: str | None = ResourceTypes.EVALUATOR.value
