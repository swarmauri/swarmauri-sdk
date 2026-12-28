from typing import Literal

from swarmauri_base.billing import SplitEntrySpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(SplitEntrySpecBase, "SplitEntrySpec")
class SplitEntrySpec(SplitEntrySpecBase):
    """Individual split entry for marketplace operations."""

    type: Literal["SplitEntrySpec"] = "SplitEntrySpec"
