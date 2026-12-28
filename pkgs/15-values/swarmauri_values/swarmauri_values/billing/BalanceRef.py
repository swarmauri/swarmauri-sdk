from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import IBalanceRef

from ._records import prepare_record, record_equal, to_payload


class BalanceRef(IBalanceRef, BaseModel):
    """Reference describing a balance snapshot."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "provider",
        "raw",
        "snapshot_id",
        "currency",
        "available_minor",
    )
    provider: str = Field(
        ..., description="Identifier for the billing provider"
    )
    raw: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Raw provider payload used to derive this reference.",
    )
    snapshot_id: str = Field(
        ..., description="Identifier for the balance snapshot"
    )
    currency: str | None = Field(
        default=None, description="Currency code for the balance amounts"
    )
    available_minor: int | None = Field(
        default=None,
        description="Available balance in the smallest currency denomination",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
