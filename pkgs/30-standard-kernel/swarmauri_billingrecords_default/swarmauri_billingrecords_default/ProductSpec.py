from typing import Literal

from swarmauri_base.billing import ProductSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ProductSpecBase, "ProductSpec")
class ProductSpec(ProductSpecBase):
    """Product creation specification."""

    type: Literal["ProductSpec"] = "ProductSpec"
