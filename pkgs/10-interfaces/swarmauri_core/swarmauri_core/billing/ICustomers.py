"""Customer management interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping

from .ICustomerRef import ICustomerRef
from .ICustomerSpec import ICustomerSpec
from .IPaymentMethodRef import IPaymentMethodRef


class ICustomers(ABC):
    """Operations for managing customers."""

    @abstractmethod
    def create_customer(
        self, spec: ICustomerSpec, *, idempotency_key: str
    ) -> ICustomerRef:
        """Create a customer profile."""

    @abstractmethod
    def get_customer(self, customer_id: str) -> ICustomerRef:
        """Retrieve a customer profile."""

    @abstractmethod
    def attach_payment_method_to_customer(
        self, customer: ICustomerRef, pm: IPaymentMethodRef
    ) -> Mapping[str, Any]:
        """Attach a payment method to a customer."""
