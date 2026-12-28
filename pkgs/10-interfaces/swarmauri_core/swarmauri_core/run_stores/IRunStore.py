from abc import ABC, abstractmethod

from .IRunCheckpoint import IRunCheckpoint


class IRunStore(ABC):
    """Persist checkpoints with atomic optimistic concurrency."""

    @abstractmethod
    def create(self, checkpoint: IRunCheckpoint) -> None:
        """Insert revision zero or raise RunConflictError."""
        pass

    @abstractmethod
    def load(self, run_id: str) -> IRunCheckpoint:
        """Load a checkpoint or raise KeyError."""
        pass

    @abstractmethod
    def save(self, checkpoint: IRunCheckpoint) -> IRunCheckpoint:
        """Save atomically or raise RunConflictError on a stale revision."""
        pass
