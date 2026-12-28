"""Description of how a payload or artifact should be verified."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .VerifyIntentBase import VerifyIntentBase


@ComponentBase.register_type(VerifyIntentBase, "VerifyIntent")
class VerifyIntent(VerifyIntentBase):
    """Description of how a payload or artifact should be verified."""

    type: Literal["VerifyIntent"] = "VerifyIntent"
