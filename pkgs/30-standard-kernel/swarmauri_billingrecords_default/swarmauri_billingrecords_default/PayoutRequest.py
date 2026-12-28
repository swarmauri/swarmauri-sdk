from typing import Literal

from swarmauri_base.billing import PayoutRequestBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(PayoutRequestBase, "PayoutRequest")
class PayoutRequest(PayoutRequestBase):
    """Payout request specification."""

    type: Literal["PayoutRequest"] = "PayoutRequest"
