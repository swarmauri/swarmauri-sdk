from typing import Literal

from swarmauri_base.billing import PaymentMethodSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PaymentMethodSpecBase, "PaymentMethodSpec")
class PaymentMethodSpec(PaymentMethodSpecBase):
    """Payment method creation specification."""

    type: Literal["PaymentMethodSpec"] = "PaymentMethodSpec"
