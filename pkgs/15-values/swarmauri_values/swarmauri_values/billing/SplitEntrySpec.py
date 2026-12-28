from typing import ClassVar

from pydantic import BaseModel, ConfigDict, Field, model_validator
from swarmauri_core.billing import ISplitEntrySpec

from ._records import prepare_record, record_equal, to_payload


class SplitEntrySpec(ISplitEntrySpec, BaseModel):
    """Individual split entry for marketplace operations."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = ("account", "share")
    model_config = ConfigDict(extra="ignore")
    account: str = Field(..., description="Destination account for the split")
    share: float = Field(
        ...,
        description="Relative share or percentage to allocate to the account",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
