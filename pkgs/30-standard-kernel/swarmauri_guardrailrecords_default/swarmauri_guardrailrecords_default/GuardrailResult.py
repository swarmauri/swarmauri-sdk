"""A policy decision with optional diagnostic information."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailResultBase


@ComponentBase.register_type(GuardrailResultBase, "GuardrailResult")
class GuardrailResult(GuardrailResultBase):
    """A policy decision with optional diagnostic information."""

    type: Literal["GuardrailResult"] = "GuardrailResult"
