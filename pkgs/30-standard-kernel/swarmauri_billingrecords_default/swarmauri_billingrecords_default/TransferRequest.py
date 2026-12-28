from typing import Literal

from swarmauri_base.billing import TransferRequestBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(TransferRequestBase, "TransferRequest")
class TransferRequest(TransferRequestBase):
    """Balance transfer request specification."""

    type: Literal["TransferRequest"] = "TransferRequest"
