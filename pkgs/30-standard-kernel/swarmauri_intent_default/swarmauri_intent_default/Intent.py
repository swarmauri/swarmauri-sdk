"""A missing operation means the caller must clarify before dispatch."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.intents import IntentBase


@ComponentBase.register_type(IntentBase, "Intent")
class Intent(IntentBase):
    """A missing operation means the caller must clarify before dispatch."""

    type: Literal["Intent"] = "Intent"
