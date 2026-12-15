from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences.DivergenceBase import DivergenceBase
from typing import Callable
from swarmauri_base.divergences.mixins import BregmanDivergenceMixin


@ComponentBase.register_type(DivergenceBase, "BregmanDivergence")
class BregmanDivergence(BregmanDivergenceMixin, DivergenceBase):
    """Inject a differentiable strictly convex potential and its
    matching gradient on finite vectors."""

    type: Literal["BregmanDivergence"] = "BregmanDivergence"

    potential_fn: Callable
    gradient_fn: Callable

    def _potential(self, x):
        return self.potential_fn(x)

    def _gradient(self, x):
        return self.gradient_fn(x)
