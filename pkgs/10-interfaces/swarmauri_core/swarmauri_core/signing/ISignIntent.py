"""Description of how a payload should be signed."""

from abc import ABC, abstractmethod
from typing import Self
from typing import Mapping
from swarmauri_core.signing.intent import Mode, Format


class ISignIntent(ABC):
    """Description of how a payload should be signed."""

    format: Format
    mode: Mode
    alg: str
    key_ref: str | None
    key_id: str | None
    hash_alg: str
    options: Mapping[str, object]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
