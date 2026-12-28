"""Evaluate supported arithmetic expressions."""

from importlib.metadata import version
from .CalculatorTool import CalculatorTool

__version__ = version("swarmauri_tool_calculator")
__all__ = ["CalculatorTool"]
