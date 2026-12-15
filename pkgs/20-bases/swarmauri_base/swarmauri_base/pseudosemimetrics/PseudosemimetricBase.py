from typing import Literal
from swarmauri_core.axioms import IPseudosemimetric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements import PairwiseMeasurementBase


@ComponentBase.register_model()
class PseudosemimetricBase(
    PairwiseMeasurementBase, IPseudosemimetric, ComponentBase
):
    """Shared pairwise operations for pseudosemimetrics."""

    resource: str | None = ResourceTypes.PSEUDOSEMIMETRIC.value
    type: Literal["PseudosemimetricBase"] = "PseudosemimetricBase"
