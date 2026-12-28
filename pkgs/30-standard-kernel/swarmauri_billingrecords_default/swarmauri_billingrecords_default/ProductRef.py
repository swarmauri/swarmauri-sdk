from typing import Literal

from swarmauri_base.billing import ProductRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ProductRefBase, "ProductRef")
class ProductRef(ProductRefBase):
    """Reference to a product managed by a billing provider."""

    type: Literal["ProductRef"] = "ProductRef"
