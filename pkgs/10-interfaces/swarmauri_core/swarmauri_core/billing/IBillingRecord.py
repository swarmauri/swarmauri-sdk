"""Provider-independent representation of a billing record."""

from abc import ABC, abstractmethod
from typing import Any


class IBillingRecord(ABC):
    """Expose domain data without SDK component metadata."""

    @abstractmethod
    def to_payload(self) -> dict[str, Any]:
        pass
