"""Payout interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping

from .IPayoutRequest import IPayoutRequest


class IPayouts(ABC):
    """Operations for creating payouts."""

    @abstractmethod
    def create_payout(
        self, req: IPayoutRequest, *, idempotency_key: str
    ) -> Mapping[str, Any]:
        """Create a payout."""
