from typing import Literal
from swarmauri_core.axioms import IQuasipseudometric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements import PairwiseMeasurementBase


@ComponentBase.register_model()
class QuasipseudometricBase(
    PairwiseMeasurementBase, IQuasipseudometric, ComponentBase
):
    """Shared pairwise operations for quasipseudometrics."""

    resource: str | None = ResourceTypes.QUASIPSEUDOMETRIC.value
    type: Literal["QuasipseudometricBase"] = "QuasipseudometricBase"
