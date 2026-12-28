"""Bind one evaluation to its policy, scope and run."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import EvaluationContextBase
from .SubjectRef import SubjectRef


@ComponentBase.register_type(EvaluationContextBase, "EvaluationContext")
class EvaluationContext(EvaluationContextBase):
    """Bind one evaluation to its policy, scope and run."""

    type: Literal["EvaluationContext"] = "EvaluationContext"
    subject: SubjectRef
