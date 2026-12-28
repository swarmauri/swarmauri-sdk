"""Associate a tool response with its call identifier."""

from importlib.metadata import version
from .FunctionMessage import FunctionMessage

__version__ = version("swarmauri_message_function")
__all__ = ["FunctionMessage"]
