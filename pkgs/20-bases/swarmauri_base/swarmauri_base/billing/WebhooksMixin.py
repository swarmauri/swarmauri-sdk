"""Mixin for webhook event parsing."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Mapping
from typing import Any, ClassVar, Type, cast

from pydantic import BaseModel, ConfigDict
from swarmauri_core.billing import IWebhookEventRef, IWebhooks

from .utils import extract_raw_payload


class WebhooksMixin(IWebhooks, BaseModel):
    """Delegates webhook parsing to the provider implementation."""

    webhook_event_ref_factory: ClassVar[Type[IWebhookEventRef]]

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def parse_event(
        self, raw_body: bytes, headers: Mapping[str, str]
    ) -> IWebhookEventRef:
        result = self._parse_event(raw_body, headers)
        if isinstance(result, IWebhookEventRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.webhook_event_ref_factory(
            event_id=str(raw.get("event_id", "")),
            provider=str(raw.get("provider", "")),
            type=str(
                raw.get(
                    "type", getattr(payload, "get", lambda *_: "")("type", "")
                )
            ),
            raw=payload,
        )

    @abstractmethod
    def _parse_event(
        self, raw_body: bytes, headers: Mapping[str, str]
    ) -> IWebhookEventRef | Mapping[str, Any]:
        """Parse the incoming webhook payload."""


__all__ = ["WebhooksMixin"]
