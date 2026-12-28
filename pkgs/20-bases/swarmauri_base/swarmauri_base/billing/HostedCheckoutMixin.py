"""Mixin implementing hosted checkout support."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Mapping
from typing import Any, ClassVar, Type, cast

from pydantic import BaseModel, ConfigDict
from swarmauri_core.billing import (
    ICheckoutIntentRef,
    ICheckoutRequest,
    IHostedCheckout,
    IPriceRef,
)

from .utils import extract_raw_payload


class HostedCheckoutMixin(IHostedCheckout, BaseModel):
    """Implements ``IHostedCheckout`` via provider-specific hooks."""

    checkout_intent_ref_factory: ClassVar[Type[ICheckoutIntentRef]]

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def create_checkout(
        self, price: IPriceRef, request: ICheckoutRequest
    ) -> ICheckoutIntentRef:
        result = self._create_checkout(price, request)
        if isinstance(result, ICheckoutIntentRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.checkout_intent_ref_factory(
            id=str(
                raw.get("id", getattr(payload, "get", lambda *_: "")("id", ""))
            ),
            provider=str(raw.get("provider", "")),
            url=str(
                raw.get("url")
                or getattr(payload, "get", lambda *_: "")("url", "")
                or getattr(price, "url", "")
            ),
            raw=payload,
        )

    @abstractmethod
    def _create_checkout(
        self, price: IPriceRef, request: ICheckoutRequest
    ) -> ICheckoutIntentRef | Mapping[str, Any]:
        """Create a provider-specific checkout session."""


__all__ = ["HostedCheckoutMixin"]
