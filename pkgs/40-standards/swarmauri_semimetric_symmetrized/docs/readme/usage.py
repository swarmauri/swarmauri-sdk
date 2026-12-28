from swarmauri_base.divergences import DivergenceBase
from swarmauri_semimetric_symmetrized import SymmetrizedSemimetric


class DirectionalCost(DivergenceBase):
    def evaluate(self, x, y):
        return max(2 * (y - x), x - y)


measurement = SymmetrizedSemimetric(divergence=DirectionalCost())
print(measurement.evaluate(1, 4))
print(measurement.evaluate_many([1, 4], [1, 4]))
