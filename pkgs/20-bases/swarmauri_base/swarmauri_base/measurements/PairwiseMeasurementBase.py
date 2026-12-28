from abc import abstractmethod

from swarmauri_core.axioms import IDissimilarity


class PairwiseMeasurementMixin(IDissimilarity):
    """Cartesian batches and sample diagnostics for a scalar measurement."""

    @abstractmethod
    def evaluate(self, x, y) -> float:
        """Compare operands in the supplied order."""

    def evaluate_many(self, xs, ys) -> list[list[float]]:
        """Materialize columns once so iterators work across all rows."""
        columns = tuple(ys)
        return [[self.evaluate(x, y) for y in columns] for x in xs]

    def check_zero_diagonal(self, x):
        return self.evaluate(x, x) == 0

    def check_non_negativity(self, x, y):
        return self.evaluate(x, y) >= 0

    def check_identity_of_indiscernibles(self, x, y):
        return (self.evaluate(x, y) == 0) == (x == y)

    def check_symmetry(self, x, y):
        return self.evaluate(x, y) == self.evaluate(y, x)


PairwiseMeasurementBase = PairwiseMeasurementMixin
