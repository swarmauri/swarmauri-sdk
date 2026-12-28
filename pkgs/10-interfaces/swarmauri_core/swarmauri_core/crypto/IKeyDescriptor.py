"""Describe a key and its version history."""

from swarmauri_core.crypto.vocabulary import (
    IExportPolicyValue,
    IKeyStateValue,
    IKeyTypeValue,
    IKeyUseValue,
)
from abc import ABC, abstractmethod
from typing import Self
from .IKeyVersionInfo import IKeyVersionInfo


class IKeyDescriptor(ABC):
    """Describe a key and its version history."""

    kid: str
    name: str | None
    key_type: IKeyTypeValue
    state: IKeyStateValue
    primary_version: int
    uses: tuple[IKeyUseValue, ...]
    export_policy: IExportPolicyValue
    tags: dict[str, str]
    versions: tuple[IKeyVersionInfo, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
