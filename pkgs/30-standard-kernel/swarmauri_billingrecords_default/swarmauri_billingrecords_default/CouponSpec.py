from typing import Literal

from swarmauri_base.billing import CouponSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(CouponSpecBase, "CouponSpec")
class CouponSpec(CouponSpecBase):
    """Coupon creation specification."""

    type: Literal["CouponSpec"] = "CouponSpec"
