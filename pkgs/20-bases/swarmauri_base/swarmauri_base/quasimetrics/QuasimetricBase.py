from typing import Literal
from swarmauri_core.quasimetrics import IQuasimetric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import (
    DistanceCompatibilityMixin,
    _MeasurementComponent,
)


@ComponentBase.register_model()
class QuasimetricBase(
    DistanceCompatibilityMixin, IQuasimetric, _MeasurementComponent
):
    """Evaluate directed costs without interchanging the two operands."""

    resource: str | None = ResourceTypes.QUASIMETRIC.value
    type: Literal["QuasimetricBase"] = "QuasimetricBase"

    def check_triangle_inequality(self, x, y, z) -> bool:
        return self.evaluate(x, z) <= self.evaluate(x, y) + self.evaluate(y, z)
