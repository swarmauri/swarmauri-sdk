from abc import abstractmethod
from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRecord import IBillingRecord


class IBillingSpec(IBillingRecord):
    """Base class for provider-agnostic billing specifications."""

    payload: Mapping[str, Any]

    @abstractmethod
    def resolve(self, field: str, default: Any = None) -> Any:
        pass
