from typing import ClassVar, Literal

from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.billing import ISplitEntrySpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, to_payload


@ComponentBase.register_model()
class SplitEntrySpecBase(ISplitEntrySpec, ComponentBase):
    """Individual split entry for marketplace operations."""

    type: Literal["SplitEntrySpecBase"] = "SplitEntrySpecBase"
    resource: Literal["SplitEntrySpec"] = (
        ResourceTypes.BILLING_SPLIT_ENTRY_SPEC.value
    )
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
