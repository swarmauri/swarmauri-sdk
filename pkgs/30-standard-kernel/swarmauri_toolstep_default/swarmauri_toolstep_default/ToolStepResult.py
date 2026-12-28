"""The settled value for one call, including a possible denial."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tool_llms import ToolStepResultBase
from .ProposedToolCall import ProposedToolCall


@ComponentBase.register_type(ToolStepResultBase, "ToolStepResult")
class ToolStepResult(ToolStepResultBase):
    """The settled value for one call, including a possible denial."""

    type: Literal["ToolStepResult"] = "ToolStepResult"
    call: ProposedToolCall
