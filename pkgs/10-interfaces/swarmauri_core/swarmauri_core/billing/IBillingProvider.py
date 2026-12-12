"""Billing provider metadata interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Collection


class IBillingProvider(ABC):
    """Shared interface for all billing providers."""

    @property
    @abstractmethod
    def capabilities(self) -> Collection[str]:
        """Return provider capabilities as capability identifiers."""

    @property
    @abstractmethod
    def api_strategies(self) -> tuple[type[Any], ...]:
        """Return strategy interfaces supported by the provider."""
