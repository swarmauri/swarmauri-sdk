from typing import Literal

from swarmauri_base.billing import CheckoutRequestBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(CheckoutRequestBase, "CheckoutRequest")
class CheckoutRequest(CheckoutRequestBase):
    """Hosted checkout request specification."""

    type: Literal["CheckoutRequest"] = "CheckoutRequest"
