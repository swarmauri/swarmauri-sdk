"""Policy inputs for agent operations."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .AgentGuardrailContextBase import AgentGuardrailContextBase


@ComponentBase.register_type(
    AgentGuardrailContextBase, "AgentGuardrailContext"
)
class AgentGuardrailContext(AgentGuardrailContextBase):
    """Policy inputs for agent operations."""

    type: Literal["AgentGuardrailContext"] = "AgentGuardrailContext"
