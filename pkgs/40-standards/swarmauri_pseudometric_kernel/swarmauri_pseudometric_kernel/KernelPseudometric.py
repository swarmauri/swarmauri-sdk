from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from typing import Callable
from math import sqrt, isfinite, fsum

from swarmauri_base.pseudometrics.PseudometricBase import PseudometricBase


@ComponentBase.register_type(PseudometricBase, "KernelPseudometric")
class KernelPseudometric(PseudometricBase):
    """Measure feature space separation using a symmetric positive
    semidefinite kernel."""

    type: Literal["KernelPseudometric"] = "KernelPseudometric"

    kernel: Callable

    def evaluate(self, x, y):
        d = fsum(
            (self.kernel(x, x), self.kernel(y, y), -2 * self.kernel(x, y))
        )
        if not isfinite(d) or d < -1e-12:
            raise ValueError("Invalid kernel distance")
        return sqrt(max(d, 0))
