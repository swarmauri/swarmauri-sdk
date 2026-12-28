"""Confirmation binding requirement expressed by the access token."""

from swarmauri_core.pop.vocabulary import IBindTypeValue
from abc import ABC, abstractmethod
from typing import Self


class ICnfBinding(ABC):
    """Confirmation binding requirement expressed by the access token."""

    bind_type: IBindTypeValue
    value_b64u: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
