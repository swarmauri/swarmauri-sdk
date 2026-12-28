"""Return a page of key summaries with an optional cursor."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto import KeySummaryPageBase
from .KeySummary import KeySummary


@ComponentBase.register_type(KeySummaryPageBase, "KeySummaryPage")
class KeySummaryPage(KeySummaryPageBase):
    """Return a page of key summaries with an optional cursor."""

    type: Literal["KeySummaryPage"] = "KeySummaryPage"
    items: tuple[KeySummary, ...]
