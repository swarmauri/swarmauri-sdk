"""Reusable component base for IExecutionDriver implementations."""

from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.executions.IExecutionDriver import IExecutionDriver

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails import GuardrailMixin


@ComponentBase.register_model()
class ExecutionDriverBase(GuardrailMixin, IExecutionDriver, ComponentBase):
    """Keep implementations compatible with component discovery."""

    _guard_operations = {"step": "workflow.step"}
    resource: str = Field(
        default=ResourceTypes.EXECUTION_DRIVER.value, frozen=True
    )
    type: Literal["ExecutionDriverBase"] = "ExecutionDriverBase"
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="forbid")
