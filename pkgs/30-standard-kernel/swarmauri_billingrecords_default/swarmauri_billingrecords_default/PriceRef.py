from typing import Literal

from swarmauri_base.billing import PriceRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PriceRefBase, "PriceRef")
class PriceRef(PriceRefBase):
    """Reference to a price record managed by a billing provider."""

    type: Literal["PriceRef"] = "PriceRef"
