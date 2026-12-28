"""Confirmation binding requirement expressed by the access token."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pop import CnfBindingBase


@ComponentBase.register_type(CnfBindingBase, "CnfBinding")
class CnfBinding(CnfBindingBase):
    """Confirmation binding requirement expressed by the access token."""

    type: Literal["CnfBinding"] = "CnfBinding"
