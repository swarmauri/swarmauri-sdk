"""Describe cooperative control supported by an execution driver."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.executions import ExecutionCapabilitiesBase


@ComponentBase.register_type(
    ExecutionCapabilitiesBase, "ExecutionCapabilities"
)
class ExecutionCapabilities(ExecutionCapabilitiesBase):
    """Describe cooperative control supported by an execution driver."""

    type: Literal["ExecutionCapabilities"] = "ExecutionCapabilities"
