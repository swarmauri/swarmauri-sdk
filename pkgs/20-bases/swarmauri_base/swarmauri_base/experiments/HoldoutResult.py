from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.HoldoutResultBase import HoldoutResultBase


@ComponentBase.register_type(HoldoutResultBase, "HoldoutResult")
class HoldoutResult(HoldoutResultBase):
    """Default HoldoutResult implementation."""

    type: Literal["HoldoutResult"] = "HoldoutResult"
