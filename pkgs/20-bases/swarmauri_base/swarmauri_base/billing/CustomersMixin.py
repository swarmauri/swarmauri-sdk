"""Mixin for customer management operations."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Mapping
from typing import Any, ClassVar, Type, cast

from pydantic import BaseModel, ConfigDict
from swarmauri_core.billing import (
    ICustomerRef,
    ICustomers,
    ICustomerSpec,
    IPaymentMethodRef,
)

from .utils import extract_raw_payload, require_idempotency


class CustomersMixin(ICustomers, BaseModel):
    """Delegates customer CRUD operations."""

    customer_ref_factory: ClassVar[Type[ICustomerRef]]

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def create_customer(
        self, spec: ICustomerSpec, *, idempotency_key: str
    ) -> ICustomerRef:
        require_idempotency(idempotency_key)
        result = self._create_customer(spec, idempotency_key=idempotency_key)
        if isinstance(result, ICustomerRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.customer_ref_factory(
            id=str(raw.get("id", "")),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    def get_customer(self, customer_id: str) -> ICustomerRef:
        result = self._get_customer(customer_id)
        if isinstance(result, ICustomerRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.customer_ref_factory(
            id=str(raw.get("id", customer_id)),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    def attach_payment_method_to_customer(
        self, customer: ICustomerRef, pm: IPaymentMethodRef
    ) -> Mapping[str, Any]:
        result = self._attach_payment_method_to_customer(customer, pm)
        return cast(Mapping[str, Any], result)

    @abstractmethod
    def _create_customer(
        self, spec: ICustomerSpec, *, idempotency_key: str
    ) -> ICustomerRef | Mapping[str, Any]:
        """Create a customer via the provider and return its reference."""

    @abstractmethod
    def _get_customer(
        self, customer_id: str
    ) -> ICustomerRef | Mapping[str, Any]:
        """Return provider data for the requested customer."""

    @abstractmethod
    def _attach_payment_method_to_customer(
        self, customer: ICustomerRef, pm: IPaymentMethodRef
    ) -> Mapping[str, Any]:
        """Associate a payment method with the given customer."""


__all__ = ["CustomersMixin"]
