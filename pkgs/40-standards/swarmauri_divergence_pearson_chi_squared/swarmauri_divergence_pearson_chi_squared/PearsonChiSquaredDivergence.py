from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences.DivergenceBase import DivergenceBase
from swarmauri_base.divergences.mixins import FDivergenceMixin


@ComponentBase.register_type(DivergenceBase, "PearsonChiSquaredDivergence")
class PearsonChiSquaredDivergence(FDivergenceMixin, DivergenceBase):
    """Compare probability vectors relative to the second operand with
    infinity for missing support."""

    type: Literal["PearsonChiSquaredDivergence"] = (
        "PearsonChiSquaredDivergence"
    )

    def _generator(self, ratio):
        return (ratio - 1) ** 2

    def _term(self, a, b):
        # Avoid squaring a potentially enormous density ratio.
        return (a - b) * ((a - b) / b)
