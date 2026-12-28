"""Describe an action and the check that resolves it."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import FindingBase


@ComponentBase.register_type(FindingBase, "Finding")
class Finding(FindingBase):
    """Describe an action and the check that resolves it."""

    type: Literal["Finding"] = "Finding"
