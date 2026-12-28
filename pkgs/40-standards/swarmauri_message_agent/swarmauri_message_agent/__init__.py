"""Standalone AgentMessage implementation."""

from importlib.metadata import version

from .AgentMessage import AgentMessage, UsageData

__version__ = version("swarmauri-message-agent")
__all__ = ["AgentMessage", "UsageData"]
