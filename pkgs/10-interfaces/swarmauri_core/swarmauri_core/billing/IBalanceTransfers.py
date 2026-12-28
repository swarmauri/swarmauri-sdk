"""Balance transfer interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping

from .IBalanceRef import IBalanceRef
from .ITransferRequest import ITransferRequest


class IBalanceTransfers(ABC):
    """Operations for balance retrieval and transfers."""

    @abstractmethod
    def get_balance(self) -> IBalanceRef:
        """Retrieve the provider balance."""

    @abstractmethod
    def create_transfer(
        self, req: ITransferRequest, *, idempotency_key: str
    ) -> Mapping[str, Any]:
        """Create a balance transfer."""
