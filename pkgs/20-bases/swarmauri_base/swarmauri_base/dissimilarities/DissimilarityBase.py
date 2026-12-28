from typing import Literal
from swarmauri_core.axioms import IDissimilarity
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements import PairwiseMeasurementBase


@ComponentBase.register_model()
class DissimilarityBase(
    PairwiseMeasurementBase, IDissimilarity, ComponentBase
):
    """Shared pairwise operations for dissimilarities."""

    resource: str | None = ResourceTypes.DISSIMILARITY.value
    type: Literal["DissimilarityBase"] = "DissimilarityBase"
