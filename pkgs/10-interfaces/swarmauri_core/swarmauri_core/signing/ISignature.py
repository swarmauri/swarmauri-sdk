"""Universal signature record supporting attached and detached modes."""

from abc import ABC, abstractmethod
from typing import Any, Self
from collections.abc import Mapping, Sequence
from typing import Mapping as TypingMapping


class ISignature(Mapping[str, object], ABC):
    """Universal signature record supporting attached and detached modes."""

    kid: str | None
    version: int | None
    format: str
    mode: str
    alg: str
    artifact: bytes | str
    hash_alg: str | None
    cert_chain_der: Sequence[bytes] | None
    headers: TypingMapping[str, Any] | None
    meta: TypingMapping[str, Any] | None
    ts: float | None
    sig: bytes | str | None
    chain: object | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
