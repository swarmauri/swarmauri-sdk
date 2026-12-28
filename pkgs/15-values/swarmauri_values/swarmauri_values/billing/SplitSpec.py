from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import ISplitSpec

from ._records import prepare_record, record_equal, resolve, to_payload
from .SplitEntrySpec import SplitEntrySpec


class SplitSpec(ISplitSpec, BaseModel):
    """Split configuration specification for marketplace operations."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "name",
        "billing_type",
        "currency",
        "entries",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    name: str | None = Field(
        default=None, description="Human readable split name"
    )
    billing_type: str | None = Field(
        default=None, description="Provider-specific split type"
    )
    currency: str | None = Field(
        default=None, description="Currency that the split applies to"
    )
    entries: tuple[SplitEntrySpec, ...] = Field(
        default_factory=tuple,
        description="Entries that participate in the split",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
