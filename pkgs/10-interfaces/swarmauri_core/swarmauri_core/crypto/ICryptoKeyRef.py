"""Identify a key version with optional public or software key data."""

from swarmauri_core.crypto.vocabulary import (
    IExportPolicyValue,
    IKeyTypeValue,
    IKeyUseValue,
)
from abc import ABC, abstractmethod
from typing import Self


class ICryptoKeyRef(ABC):
    """Identify a key version with optional public or software key data."""

    kid: str
    version: int
    key_type: IKeyTypeValue
    uses: tuple[IKeyUseValue, ...]
    export_policy: IExportPolicyValue
    uri: str | None
    material: bytes | str | None
    public: bytes | str | None
    tags: dict[str, object] | None
    fingerprint: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
