"""Summarize the current state and permitted uses of a key."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto import KeySummaryBase


@ComponentBase.register_type(KeySummaryBase, "KeySummary")
class KeySummary(KeySummaryBase):
    """Summarize the current state and permitted uses of a key."""

    type: Literal["KeySummary"] = "KeySummary"
