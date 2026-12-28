from typing import Literal

from swarmauri_base.billing import PaymentIntentRequestBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PaymentIntentRequestBase, "PaymentIntentRequest")
class PaymentIntentRequest(PaymentIntentRequestBase):
    """Payment intent request specification."""

    type: Literal["PaymentIntentRequest"] = "PaymentIntentRequest"
