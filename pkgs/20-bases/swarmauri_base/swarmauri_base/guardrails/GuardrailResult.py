"""A policy decision with optional diagnostic information."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .GuardrailResultBase import GuardrailResultBase


@ComponentBase.register_type(GuardrailResultBase, "GuardrailResult")
class GuardrailResult(GuardrailResultBase):
    """A policy decision with optional diagnostic information."""

    type: Literal["GuardrailResult"] = "GuardrailResult"
