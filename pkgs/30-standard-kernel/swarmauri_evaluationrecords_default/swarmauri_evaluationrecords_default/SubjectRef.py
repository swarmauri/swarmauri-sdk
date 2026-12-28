"""Identify a subject at a specific revision."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import SubjectRefBase


@ComponentBase.register_type(SubjectRefBase, "SubjectRef")
class SubjectRef(SubjectRefBase):
    """Identify a subject at a specific revision."""

    type: Literal["SubjectRef"] = "SubjectRef"
