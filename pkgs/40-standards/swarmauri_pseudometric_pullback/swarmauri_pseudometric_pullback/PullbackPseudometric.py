from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pseudometrics.PairwisePseudometricBase import (
    PairwisePseudometricBase,
)
from typing import Callable, Any

from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase


@ComponentBase.register_type(PseudometricBase, "PullbackPseudometric")
class PullbackPseudometric(PairwisePseudometricBase):
    """Compare deterministic representations using an injected metric or
    a distance callable."""

    type: Literal["PullbackPseudometric"] = "PullbackPseudometric"

    transform: Callable
    metric: Any

    def distance(self, x, y):
        measure = getattr(self.metric, "distance", self.metric)
        return float(measure(self.transform(x), self.transform(y)))
