from typing import Literal
from swarmauri_core.axioms import IDivergence
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements import PairwiseMeasurementBase


@ComponentBase.register_model()
class DivergenceBase(
    PairwiseMeasurementBase,
    IDivergence,
    ComponentBase,
):
    """Shared pairwise operations for divergences."""

    resource: str | None = ResourceTypes.DIVERGENCE.value
    type: Literal["DivergenceBase"] = "DivergenceBase"
