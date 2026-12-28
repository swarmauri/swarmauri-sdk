"""Promotion and coupon interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping

from .ICouponSpec import ICouponSpec
from .IPromotionSpec import IPromotionSpec


class IPromotions(ABC):
    """Operations for managing promotions."""

    @abstractmethod
    def create_coupon(
        self, spec: ICouponSpec, *, idempotency_key: str
    ) -> Mapping[str, Any]:
        """Create a coupon."""

    @abstractmethod
    def create_promotion(
        self, spec: IPromotionSpec, *, idempotency_key: str
    ) -> Mapping[str, Any]:
        """Create a promotion."""
