from typing import Literal
from swarmauri_toolkit_client import ClientTool
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ToolBase, "MCPTool")
class MCPTool(ClientTool):
    type: Literal["MCPTool"] = "MCPTool"
