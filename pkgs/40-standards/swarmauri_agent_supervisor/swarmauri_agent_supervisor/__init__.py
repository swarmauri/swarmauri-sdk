"""Assign task-scoped work to SDK agents and coordinate their results."""

from .SupervisorAgent import AgentWorkerDriver, Assignment, SupervisorAgent

__version__ = "0.1.0"
__all__ = ["SupervisorAgent", "AgentWorkerDriver", "Assignment"]
