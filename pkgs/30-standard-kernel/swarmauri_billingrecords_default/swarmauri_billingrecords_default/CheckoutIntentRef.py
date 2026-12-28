from typing import Literal

from swarmauri_base.billing import CheckoutIntentRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(CheckoutIntentRefBase, "CheckoutIntentRef")
class CheckoutIntentRef(CheckoutIntentRefBase):
    """Reference to a hosted checkout intent."""

    type: Literal["CheckoutIntentRef"] = "CheckoutIntentRef"
