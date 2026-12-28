from typing import Literal

from swarmauri_base.billing import PromotionSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PromotionSpecBase, "PromotionSpec")
class PromotionSpec(PromotionSpecBase):
    """Promotion creation specification."""

    type: Literal["PromotionSpec"] = "PromotionSpec"
