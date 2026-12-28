"""Runtime policy controls applied during PoP verification."""

from swarmauri_core.pop.vocabulary import IBindTypeValue
from abc import ABC, abstractmethod
from typing import Self, Iterable


class IPoPVerifyPolicy(ABC):
    """Runtime policy controls applied during PoP verification."""

    alg_allow: Iterable[str]
    max_skew_s: int
    require_ath: bool
    require_bind: IBindTypeValue | None
    htu_exact: bool

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
