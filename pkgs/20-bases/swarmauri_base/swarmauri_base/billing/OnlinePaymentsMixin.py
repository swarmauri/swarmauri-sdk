"""Mixin for online payment operations."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Mapping
from typing import Any, ClassVar, Type, cast

from pydantic import BaseModel, ConfigDict
from swarmauri_core.billing import (
    IOnlinePayments,
    IPaymentIntentRequest,
    IPaymentRef,
)

from .utils import extract_raw_payload


class OnlinePaymentsMixin(IOnlinePayments, BaseModel):
    """Utility methods for common payment intent workflows."""

    payment_ref_factory: ClassVar[Type[IPaymentRef]]

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def create_payment_intent(self, req: IPaymentIntentRequest) -> IPaymentRef:
        result = self._create_payment_intent(req)
        if isinstance(result, IPaymentRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.payment_ref_factory(
            id=str(raw.get("id", "")),
            status=str(raw.get("status", "")),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    def capture_payment(
        self, payment_id: str, *, idempotency_key: str | None = None
    ) -> IPaymentRef:
        result = self._capture_payment(
            payment_id, idempotency_key=idempotency_key
        )
        if isinstance(result, IPaymentRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.payment_ref_factory(
            id=str(raw.get("id", payment_id)),
            status=str(raw.get("status", "")),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    def cancel_payment(
        self,
        payment_id: str,
        *,
        reason: str | None = None,
        idempotency_key: str | None = None,
    ) -> IPaymentRef:
        result = self._cancel_payment(
            payment_id, reason=reason, idempotency_key=idempotency_key
        )
        if isinstance(result, IPaymentRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.payment_ref_factory(
            id=str(raw.get("id", payment_id)),
            status=str(raw.get("status", "")),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    @abstractmethod
    def _create_payment_intent(
        self, req: IPaymentIntentRequest
    ) -> IPaymentRef | Mapping[str, Any]:
        """Create a payment intent with the provider."""

    @abstractmethod
    def _capture_payment(
        self, payment_id: str, *, idempotency_key: str | None = None
    ) -> IPaymentRef | Mapping[str, Any]:
        """Capture a previously authorized payment."""

    @abstractmethod
    def _cancel_payment(
        self,
        payment_id: str,
        *,
        reason: str | None = None,
        idempotency_key: str | None = None,
    ) -> IPaymentRef | Mapping[str, Any]:
        """Cancel or void a payment intent."""


__all__ = ["OnlinePaymentsMixin"]
