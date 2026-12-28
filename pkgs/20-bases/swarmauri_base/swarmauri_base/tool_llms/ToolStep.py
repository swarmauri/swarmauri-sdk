"""A model response and the original items needed to continue."""

from typing import Literal
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tool_llms import ToolStepBase
from .ProposedToolCall import ProposedToolCall


@ComponentBase.register_type(ToolStepBase, "ToolStep")
class ToolStep(ToolStepBase):
    """A model response and the original items needed to continue."""

    type: Literal["ToolStep"] = "ToolStep"
    calls: list[ProposedToolCall] = Field(default_factory=list)
