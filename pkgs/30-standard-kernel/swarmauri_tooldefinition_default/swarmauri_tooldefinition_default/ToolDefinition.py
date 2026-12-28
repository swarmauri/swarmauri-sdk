"""Describe an addressable tool and its input and output schemas."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools import ToolDefinitionBase


@ComponentBase.register_type(ToolDefinitionBase, "ToolDefinition")
class ToolDefinition(ToolDefinitionBase):
    """Describe an addressable tool and its input and output schemas."""

    type: Literal["ToolDefinition"] = "ToolDefinition"
