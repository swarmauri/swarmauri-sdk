from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import DistanceCompatibility
from swarmauri_core.axioms import ISemimetric


@ComponentBase.register_model()
class SemimetricBase(DistanceCompatibility, ISemimetric, ComponentBase):
    """Symmetric and separating, with no triangle requirement."""

    resource: str | None = ResourceTypes.SEMIMETRIC.value
    type: Literal["SemimetricBase"] = "SemimetricBase"
