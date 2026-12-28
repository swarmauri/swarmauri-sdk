"""Webhook interface."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Mapping

from .IWebhookEventRef import IWebhookEventRef


class IWebhooks(ABC):
    """Operations for webhook processing."""

    @abstractmethod
    def parse_event(
        self, raw_body: bytes, headers: Mapping[str, str]
    ) -> IWebhookEventRef:
        """Parse a webhook event."""
