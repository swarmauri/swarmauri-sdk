from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.evaluators import ICheck
from .StructuredEvaluatorBase import StructuredEvaluatorBase


@ComponentBase.register_model()
class CheckBase(ICheck, StructuredEvaluatorBase):
    """Assess one named expectation."""
