from typing import Literal
from swarmauri_core.axioms import IQuasipseudometric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements import PairwiseMeasurementMixin


@ComponentBase.register_model()
class QuasipseudometricBase(
    PairwiseMeasurementMixin, IQuasipseudometric, ComponentBase
):
    """Shared pairwise operations for quasipseudometrics."""

    resource: str | None = ResourceTypes.QUASIPSEUDOMETRIC.value
    type: Literal["QuasipseudometricBase"] = "QuasipseudometricBase"
