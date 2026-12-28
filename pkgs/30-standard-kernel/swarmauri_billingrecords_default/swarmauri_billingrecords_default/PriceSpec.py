from typing import Literal

from swarmauri_base.billing import PriceSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PriceSpecBase, "PriceSpec")
class PriceSpec(PriceSpecBase):
    """Price creation specification."""

    type: Literal["PriceSpec"] = "PriceSpec"
