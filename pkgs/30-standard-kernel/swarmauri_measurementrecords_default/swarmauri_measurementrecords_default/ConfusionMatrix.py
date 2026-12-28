from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.ConfusionMatrixBase import ConfusionMatrixBase


@ComponentBase.register_type(ConfusionMatrixBase, "ConfusionMatrix")
class ConfusionMatrix(ConfusionMatrixBase):
    """Default ConfusionMatrix implementation."""

    type: Literal["ConfusionMatrix"] = "ConfusionMatrix"
