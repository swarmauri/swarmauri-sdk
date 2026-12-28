"""Hosted checkout interface."""

from __future__ import annotations

from abc import ABC, abstractmethod

from .ICheckoutIntentRef import ICheckoutIntentRef
from .ICheckoutRequest import ICheckoutRequest
from .IPriceRef import IPriceRef


class IHostedCheckout(ABC):
    """Operations for hosted checkout flows."""

    @abstractmethod
    def create_checkout(
        self, price: IPriceRef, request: ICheckoutRequest
    ) -> ICheckoutIntentRef:
        """Create a hosted checkout intent for the supplied price."""
