from collections.abc import Awaitable, Callable
from typing import Literal

from pydantic import ConfigDict

from swarmauri_base.guardrails.GuardrailMixin import GuardrailMixin

from swarmauri_values.tools import ToolExecutionRequest, ApprovalSettings

ApprovalCallback = Callable[[ToolExecutionRequest], bool | Awaitable[bool]]


class ToolExecutionPolicy(GuardrailMixin, ApprovalSettings):
    approval_callback: ApprovalCallback | None = None
    type: Literal["ToolExecutionPolicy"] = "ToolExecutionPolicy"
    model_config = ConfigDict(arbitrary_types_allowed=True)
