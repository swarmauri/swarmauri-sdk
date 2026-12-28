"""Mixin providing payment method helpers."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Mapping, Sequence
from typing import Any, ClassVar, Type, cast

from pydantic import BaseModel, ConfigDict
from swarmauri_core.billing import (
    ICustomerRef,
    IPaymentMethodRef,
    IPaymentMethods,
    IPaymentMethodSpec,
)

from .utils import extract_raw_payload, require_idempotency


class PaymentMethodsMixin(IPaymentMethods, BaseModel):
    """Delegates payment method management operations."""

    payment_method_ref_factory: ClassVar[Type[IPaymentMethodRef]]

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def create_payment_method(
        self, spec: IPaymentMethodSpec, *, idempotency_key: str
    ) -> IPaymentMethodRef:
        require_idempotency(idempotency_key)
        result = self._create_payment_method(
            spec, idempotency_key=idempotency_key
        )
        if isinstance(result, IPaymentMethodRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.payment_method_ref_factory(
            id=str(raw.get("id", "")),
            provider=str(raw.get("provider", "")),
            billing_type=raw.get("type"),
            raw=payload,
        )

    def detach_payment_method(
        self, payment_method_id: str
    ) -> Mapping[str, Any]:
        return self._detach_payment_method(payment_method_id)

    def list_payment_methods(
        self,
        customer: ICustomerRef,
        *,
        type: str | None = None,
        limit: int = 10,
    ) -> Sequence[IPaymentMethodRef]:
        result = self._list_payment_methods(customer, type=type, limit=limit)
        if isinstance(result, Sequence):
            items: Sequence[Any] = result
        else:
            items = (result,) if result is not None else tuple()
        refs: tuple[IPaymentMethodRef, ...] = tuple(
            item
            if isinstance(item, IPaymentMethodRef)
            else self.payment_method_ref_factory(
                id=str(cast(Mapping[str, Any], item).get("id", "")),
                provider=str(
                    cast(Mapping[str, Any], item).get("provider", "")
                ),
                billing_type=cast(Mapping[str, Any], item).get("type"),
                raw=extract_raw_payload(cast(Mapping[str, Any], item)),
            )
            for item in items
        )
        return refs

    @abstractmethod
    def _create_payment_method(
        self, spec: IPaymentMethodSpec, *, idempotency_key: str
    ) -> IPaymentMethodRef | Mapping[str, Any]:
        """Create a new payment method with the provider."""

    @abstractmethod
    def _detach_payment_method(
        self, payment_method_id: str
    ) -> Mapping[str, Any]:
        """Detach the given payment method from its customer."""

    @abstractmethod
    def _list_payment_methods(
        self,
        customer: ICustomerRef,
        *,
        type: str | None = None,
        limit: int = 10,
    ) -> (
        Sequence[IPaymentMethodRef]
        | Sequence[Mapping[str, Any]]
        | Mapping[str, Any]
        | None
    ):
        """List payment methods for the provided customer."""


__all__ = ["PaymentMethodsMixin"]
