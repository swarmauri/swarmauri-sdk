"""Pipelines runtime enums."""

from enum import Enum


class PipelineStatus(Enum):
    """
    Enum representing the status of a pipeline execution.
    """

    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    STOPPED = "stopped"
