from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from typing import Callable, Any

from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase


@ComponentBase.register_type(PseudometricBase, "PullbackPseudometric")
class PullbackPseudometric(PseudometricBase):
    """Compare deterministic representations using an injected metric or
    a distance callable."""

    type: Literal["PullbackPseudometric"] = "PullbackPseudometric"

    transform: Callable
    metric: Any

    def evaluate(self, x, y):
        measure = getattr(self.metric, "evaluate", None) or getattr(
            self.metric, "distance", self.metric
        )
        return float(measure(self.transform(x), self.transform(y)))
