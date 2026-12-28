"""Universal signature record supporting attached and detached modes."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .SignatureBase import SignatureBase


@ComponentBase.register_type(SignatureBase, "Signature")
class Signature(SignatureBase):
    """Universal signature record supporting attached and detached modes."""

    type: Literal["Signature"] = "Signature"
