from typing import Generic
from swarmauri_core.evaluators.IEvaluator import IEvaluator, Subject, Result
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


class _EvaluatorComponent(ComponentBase, Generic[Subject, Result]):
    """Place Generic after Pydantic BaseModel in the combined MRO."""


@ComponentBase.register_model()
class StructuredEvaluatorBase(IEvaluator, _EvaluatorComponent):
    """Shared SDK identity for typed evaluations."""

    resource: str | None = ResourceTypes.EVALUATOR.value
