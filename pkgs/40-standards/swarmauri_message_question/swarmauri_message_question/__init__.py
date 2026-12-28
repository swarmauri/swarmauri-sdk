"""Standalone QuestionMessage implementation."""

from importlib.metadata import version

from .QuestionMessage import QuestionMessage

__version__ = version("swarmauri-message-question")
__all__ = ["QuestionMessage"]
