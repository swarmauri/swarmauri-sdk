"""A call correlated by the runner ID and, when available, provider ID."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tool_llms import ProposedToolCallBase


@ComponentBase.register_type(ProposedToolCallBase, "ProposedToolCall")
class ProposedToolCall(ProposedToolCallBase):
    """A call correlated by the runner ID and, when available, provider ID."""

    type: Literal["ProposedToolCall"] = "ProposedToolCall"
