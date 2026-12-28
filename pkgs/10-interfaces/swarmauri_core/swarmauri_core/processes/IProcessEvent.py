"""Report output bytes or the final process outcome."""

from abc import ABC, abstractmethod
from typing import Literal, Self


class IProcessEvent(ABC):
    """Report output bytes or the final process outcome."""

    sequence: int
    kind: Literal["stdout", "stderr", "exit"]
    data: bytes
    exit_code: int | None
    outcome: Literal["exited", "cancelled", "timed_out"] | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
