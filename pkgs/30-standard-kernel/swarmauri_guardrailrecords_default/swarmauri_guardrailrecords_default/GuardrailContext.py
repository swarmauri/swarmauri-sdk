"""An operation and optional inputs, outputs and policy-specific data."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.guardrails import GuardrailContextBase


@ComponentBase.register_type(GuardrailContextBase, "GuardrailContext")
class GuardrailContext(GuardrailContextBase):
    """An operation and optional inputs, outputs and policy-specific data."""

    type: Literal["GuardrailContext"] = "GuardrailContext"
