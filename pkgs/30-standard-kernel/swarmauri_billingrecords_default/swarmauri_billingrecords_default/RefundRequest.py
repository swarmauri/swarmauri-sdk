from typing import Literal

from swarmauri_base.billing import RefundRequestBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(RefundRequestBase, "RefundRequest")
class RefundRequest(RefundRequestBase):
    """Refund request specification."""

    type: Literal["RefundRequest"] = "RefundRequest"
