from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences import DivergenceBase
from swarmauri_core.divergences import IDivergence


@ComponentBase.register_type(DivergenceBase, "ReverseDivergence")
class ReverseDivergence(DivergenceBase):
    """Reverse the operands of an injected
    divergence for directed comparisons."""

    type: Literal["ReverseDivergence"] = "ReverseDivergence"
    divergence: IDivergence

    def evaluate(self, x, y) -> float:
        return self.divergence.evaluate(y, x)
