from typing import Literal

from swarmauri_base.billing import PaymentRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PaymentRefBase, "PaymentRef")
class PaymentRef(PaymentRefBase):
    """Reference to a payment intent or object."""

    type: Literal["PaymentRef"] = "PaymentRef"
