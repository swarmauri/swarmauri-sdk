"""Carry a wrapped key and its recipient identifier."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mre_crypto import RecipientInfoBase


@ComponentBase.register_type(RecipientInfoBase, "RecipientInfo")
class RecipientInfo(RecipientInfoBase):
    """Carry a wrapped key and its recipient identifier."""

    type: Literal["RecipientInfo"] = "RecipientInfo"
