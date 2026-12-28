"""A pipeline dispatch with its configured execution mode."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .PipelineGuardrailContextBase import PipelineGuardrailContextBase


@ComponentBase.register_type(
    PipelineGuardrailContextBase, "PipelineGuardrailContext"
)
class PipelineGuardrailContext(PipelineGuardrailContextBase):
    """A pipeline dispatch with its configured execution mode."""

    type: Literal["PipelineGuardrailContext"] = "PipelineGuardrailContext"
