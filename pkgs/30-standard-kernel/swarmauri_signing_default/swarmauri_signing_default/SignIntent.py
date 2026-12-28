"""Description of how a payload should be signed."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.signing import SignIntentBase


@ComponentBase.register_type(SignIntentBase, "SignIntent")
class SignIntent(SignIntentBase):
    """Description of how a payload should be signed."""

    type: Literal["SignIntent"] = "SignIntent"
