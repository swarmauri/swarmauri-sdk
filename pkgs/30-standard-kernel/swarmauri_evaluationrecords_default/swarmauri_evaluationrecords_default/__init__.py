"""Default records and the portable structured evaluation schema."""

from typing import Annotated
from pydantic import TypeAdapter, PlainSerializer
from .SubjectRef import SubjectRef
from .EvaluationContext import EvaluationContext
from .Expectation import Expectation
from .Evidence import Evidence
from .EvaluationObservation import EvaluationObservation
from .Finding import Finding
from .CheckResult import CheckResult
from .EvaluationResult import EvaluationResult

__version__ = "0.1.0"

result_schema = TypeAdapter(
    Annotated[
        EvaluationResult,
        PlainSerializer(lambda value: value.to_payload(), return_type=dict),
    ]
)
__all__ = [
    "SubjectRef",
    "EvaluationContext",
    "Expectation",
    "Evidence",
    "EvaluationObservation",
    "Finding",
    "CheckResult",
    "EvaluationResult",
    "result_schema",
]
