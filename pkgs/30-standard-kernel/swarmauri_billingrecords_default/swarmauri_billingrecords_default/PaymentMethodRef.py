from typing import Literal

from swarmauri_base.billing import PaymentMethodRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PaymentMethodRefBase, "PaymentMethodRef")
class PaymentMethodRef(PaymentMethodRefBase):
    """Reference to a payment method record."""

    type: Literal["PaymentMethodRef"] = "PaymentMethodRef"
