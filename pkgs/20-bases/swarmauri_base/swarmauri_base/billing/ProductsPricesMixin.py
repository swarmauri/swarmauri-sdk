"""Mixin implementing the product and price catalog interface."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Mapping
from typing import Any, ClassVar, Type, cast

from pydantic import BaseModel, ConfigDict
from swarmauri_core.billing import (
    IPriceRef,
    IPriceSpec,
    IProductRef,
    IProductSpec,
    IProductsPrices,
)

from .utils import extract_raw_payload, require_idempotency


class ProductsPricesMixin(IProductsPrices, BaseModel):
    """Common helpers for product and price lifecycle operations."""

    price_ref_factory: ClassVar[Type[IPriceRef]]
    product_ref_factory: ClassVar[Type[IProductRef]]

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def create_product(
        self, product_spec: IProductSpec, *, idempotency_key: str
    ) -> IProductRef:
        require_idempotency(idempotency_key)
        result = self._create_product(
            product_spec, idempotency_key=idempotency_key
        )
        if isinstance(result, IProductRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.product_ref_factory(
            id=str(raw.get("id", "")),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    def create_price(
        self,
        product: IProductRef,
        price_spec: IPriceSpec,
        *,
        idempotency_key: str,
    ) -> IPriceRef:
        require_idempotency(idempotency_key)
        result = self._create_price(
            product, price_spec, idempotency_key=idempotency_key
        )
        if isinstance(result, IPriceRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.price_ref_factory(
            id=str(raw.get("id", "")),
            product_id=str(raw.get("product_id", getattr(product, "id", ""))),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    @abstractmethod
    def _create_product(
        self, product_spec: IProductSpec, *, idempotency_key: str
    ) -> IProductRef | Mapping[str, Any]:
        """
        Return a provider-specific representation for the created product.
        """

    @abstractmethod
    def _create_price(
        self,
        product: IProductRef,
        price_spec: IPriceSpec,
        *,
        idempotency_key: str,
    ) -> IPriceRef | Mapping[str, Any]:
        """Return a provider-specific representation for the created price."""


__all__ = ["ProductsPricesMixin"]
