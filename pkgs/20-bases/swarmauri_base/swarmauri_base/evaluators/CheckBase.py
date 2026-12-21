from swarmauri_core.evaluators import ICheck
from .StructuredEvaluatorBase import StructuredEvaluatorBase


class CheckBase(StructuredEvaluatorBase, ICheck):
    """Assess one named expectation."""
