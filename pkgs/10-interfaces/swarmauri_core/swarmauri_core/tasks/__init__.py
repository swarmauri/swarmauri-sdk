"""Shared tasks contracts."""

from .ITaskRecord import ITaskRecord
from .ITaskStore import ITaskStore
from .ITaskManager import ITaskManager

__all__ = ["ITaskStore", "ITaskManager", "ITaskRecord"]
