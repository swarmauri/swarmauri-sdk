"""Payment method interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping, Sequence

from .ICustomerRef import ICustomerRef
from .IPaymentMethodRef import IPaymentMethodRef
from .IPaymentMethodSpec import IPaymentMethodSpec


class IPaymentMethods(ABC):
    """Operations for managing payment methods."""

    @abstractmethod
    def create_payment_method(
        self, spec: IPaymentMethodSpec, *, idempotency_key: str
    ) -> IPaymentMethodRef:
        """Create a payment method."""

    @abstractmethod
    def detach_payment_method(
        self, payment_method_id: str
    ) -> Mapping[str, Any]:
        """Detach a payment method."""

    @abstractmethod
    def list_payment_methods(
        self,
        customer: ICustomerRef,
        *,
        type: str | None = None,
        limit: int = 10,
    ) -> Sequence[IPaymentMethodRef]:
        """List payment methods for a customer."""
