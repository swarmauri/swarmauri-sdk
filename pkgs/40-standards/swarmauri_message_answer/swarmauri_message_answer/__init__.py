"""Standalone AnswerMessage implementation."""

from importlib.metadata import version

from .AnswerMessage import AnswerMessage

__version__ = version("swarmauri-message-answer")
__all__ = ["AnswerMessage"]
