"""Online payments (payment intent) interface."""

from __future__ import annotations

from abc import ABC, abstractmethod

from .IPaymentIntentRequest import IPaymentIntentRequest
from .IPaymentRef import IPaymentRef


class IOnlinePayments(ABC):
    """Operations for managing payment intents."""

    @abstractmethod
    def create_payment_intent(self, req: IPaymentIntentRequest) -> IPaymentRef:
        """Create a payment intent."""

    @abstractmethod
    def capture_payment(
        self, payment_id: str, *, idempotency_key: str | None = None
    ) -> IPaymentRef:
        """Capture a payment intent."""

    @abstractmethod
    def cancel_payment(
        self,
        payment_id: str,
        *,
        reason: str | None = None,
        idempotency_key: str | None = None,
    ) -> IPaymentRef:
        """Cancel a payment intent."""
