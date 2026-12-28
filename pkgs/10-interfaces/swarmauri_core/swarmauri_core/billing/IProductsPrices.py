"""Product and price catalog interface."""

from __future__ import annotations

from abc import ABC, abstractmethod

from .IPriceRef import IPriceRef
from .IPriceSpec import IPriceSpec
from .IProductRef import IProductRef
from .IProductSpec import IProductSpec


class IProductsPrices(ABC):
    """Operations for managing products and prices."""

    @abstractmethod
    def create_product(
        self, product_spec: IProductSpec, *, idempotency_key: str
    ) -> IProductRef:
        """Create a product on the provider."""

    @abstractmethod
    def create_price(
        self,
        product: IProductRef,
        price_spec: IPriceSpec,
        *,
        idempotency_key: str,
    ) -> IPriceRef:
        """Create a price for the given product."""
