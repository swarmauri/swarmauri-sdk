"""Summarize the current state and permitted uses of a key."""

from swarmauri_core.crypto.vocabulary import (
    IKeyStateValue,
    IKeyTypeValue,
    IKeyUseValue,
)
from abc import ABC, abstractmethod
from typing import Self


class IKeySummary(ABC):
    """Summarize the current state and permitted uses of a key."""

    kid: str
    name: str | None
    key_type: IKeyTypeValue
    state: IKeyStateValue
    primary_version: int
    uses: tuple[IKeyUseValue, ...]
    tags: dict[str, str]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
