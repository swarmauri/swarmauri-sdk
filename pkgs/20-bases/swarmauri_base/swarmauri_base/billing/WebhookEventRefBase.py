from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IWebhookEventRef

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, to_payload


@ComponentBase.register_model()
class WebhookEventRefBase(IWebhookEventRef, ComponentBase):
    """Reference representing a parsed webhook event."""

    type: Literal["WebhookEventRefBase"] = "WebhookEventRefBase"
    resource: Literal["WebhookEventRef"] = (
        ResourceTypes.BILLING_WEBHOOK_EVENT_REF.value
    )
    billing_fields: ClassVar[tuple[str, ...]] = (
        "provider",
        "raw",
        "event_id",
        "billing_type",
    )
    provider: str = Field(
        ..., description="Identifier for the billing provider"
    )
    raw: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Raw provider payload used to derive this reference.",
    )
    event_id: str = Field(
        ..., description="Event identifier returned by the provider"
    )
    billing_type: str | None = Field(
        default=None, description="Provider event type"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
