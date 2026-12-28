"""Description of how a payload or artifact should be verified."""

from abc import ABC, abstractmethod
from typing import Self
from typing import Mapping
from swarmauri_core.signing.intent import Mode, Format


class IVerifyIntent(ABC):
    """Description of how a payload or artifact should be verified."""

    format: Format
    mode: Mode
    options: Mapping[str, object]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
