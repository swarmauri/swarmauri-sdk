from swarmauri_core.pseudometrics.IPseudometric import IPseudometric
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.measurements.pairwise import (
    DistanceCompatibilityMixin,
    _MeasurementComponent,
)


@ComponentBase.register_model()
class PseudometricBase(
    DistanceCompatibilityMixin, IPseudometric, _MeasurementComponent
):
    """Implement evaluate for new providers. Existing distance methods work."""

    resource: str | None = ResourceTypes.PSEUDOMETRIC.value

    def check_triangle_inequality(self, x, y, z):
        return self.evaluate(x, z) <= self.evaluate(x, y) + self.evaluate(y, z)

    def check_weak_identity(self, x, y):
        """Check the zero diagonal without imposing separation."""
        return self.check_zero_diagonal(x) and self.check_zero_diagonal(y)
