"""Describe a command and its execution context."""

from abc import ABC, abstractmethod
from typing import Mapping, Self


class IProcessRequest(ABC):
    """Describe a command and its execution context."""

    argv: tuple[str, ...]
    cwd: str | None
    env: Mapping[str, str] | None
    timeout: float | None
    workspace: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
