from typing import Literal

from swarmauri_base.billing import CustomerSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(CustomerSpecBase, "CustomerSpec")
class CustomerSpec(CustomerSpecBase):
    """Customer creation specification."""

    type: Literal["CustomerSpec"] = "CustomerSpec"
