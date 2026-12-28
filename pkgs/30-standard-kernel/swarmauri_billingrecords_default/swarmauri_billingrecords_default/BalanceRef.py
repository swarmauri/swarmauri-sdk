from typing import Literal

from swarmauri_base.billing import BalanceRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(BalanceRefBase, "BalanceRef")
class BalanceRef(BalanceRefBase):
    """Reference describing a balance snapshot."""

    type: Literal["BalanceRef"] = "BalanceRef"
