from typing import Literal

from pydantic import Field
from swarmauri_base.billing import SplitSpecBase
from swarmauri_base.ComponentBase import ComponentBase

from .SplitEntrySpec import SplitEntrySpec


@ComponentBase.register_type(SplitSpecBase, "SplitSpec")
class SplitSpec(SplitSpecBase):
    """Split configuration specification for marketplace operations."""

    type: Literal["SplitSpec"] = "SplitSpec"
    entries: tuple[SplitEntrySpec, ...] = Field(
        default_factory=tuple,
        description="Entries that participate in the split",
    )
