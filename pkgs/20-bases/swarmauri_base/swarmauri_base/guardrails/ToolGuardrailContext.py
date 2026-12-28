"""Policy inputs for tool operations."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .ToolGuardrailContextBase import ToolGuardrailContextBase


@ComponentBase.register_type(ToolGuardrailContextBase, "ToolGuardrailContext")
class ToolGuardrailContext(ToolGuardrailContextBase):
    """Policy inputs for tool operations."""

    type: Literal["ToolGuardrailContext"] = "ToolGuardrailContext"
