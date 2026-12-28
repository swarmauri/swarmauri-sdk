"""Build registered agent types by name."""

from importlib.metadata import version
from .AgentFactory import AgentFactory

__version__ = version("swarmauri_factory_agent")
__all__ = ["AgentFactory"]
