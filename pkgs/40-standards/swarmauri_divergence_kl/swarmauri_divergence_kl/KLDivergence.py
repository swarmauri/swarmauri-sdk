from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.divergences.DivergenceBase import DivergenceBase
from swarmauri_base.divergences.mixins import FDivergenceMixin
from math import log


@ComponentBase.register_type(DivergenceBase, "KLDivergence")
class KLDivergence(FDivergenceMixin, DivergenceBase):
    """Measure information loss in nats with infinity for missing
    reference support."""

    type: Literal["KLDivergence"] = "KLDivergence"

    def _generator(self, ratio):
        return ratio * log(ratio) if ratio else 0.0

    def _term(self, a, b):
        return a * (log(a) - log(b)) if a else 0.0
