"""Send JSON requests within configured HTTP origin and method restrictions."""

from importlib.metadata import version
from .JSONRequestsTool import JSONRequestsTool

__version__ = version("swarmauri_tool_jsonrequests")
__all__ = ["JSONRequestsTool"]
