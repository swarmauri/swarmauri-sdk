from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import ISubscriptionSpec

from ._records import prepare_record, record_equal, resolve, to_payload
from .SubscriptionItemSpec import SubscriptionItemSpec


class SubscriptionSpec(ISubscriptionSpec, BaseModel):
    """Subscription creation specification."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "customer_id",
        "items",
        "trial_end",
        "collection_method",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    customer_id: str | None = Field(
        default=None, description="Identifier for the subscribing customer"
    )
    items: tuple[SubscriptionItemSpec, ...] = Field(
        default_factory=tuple,
        description="Collection of subscription items to provision",
    )
    trial_end: int | None = Field(
        default=None,
        description="Unix timestamp indicating when a trial should end",
    )
    collection_method: str | None = Field(
        default=None,
        description=(
            "Collection method accepted by the provider (e.g. "
            "charge_automatically)"
        ),
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata associated with the subscription"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
