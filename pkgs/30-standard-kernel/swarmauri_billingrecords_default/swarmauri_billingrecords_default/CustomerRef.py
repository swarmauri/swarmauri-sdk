from typing import Literal

from swarmauri_base.billing import CustomerRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(CustomerRefBase, "CustomerRef")
class CustomerRef(CustomerRefBase):
    """Reference to a customer profile."""

    type: Literal["CustomerRef"] = "CustomerRef"
