from abc import abstractmethod
from swarmauri_core.axioms import IDivergence


class IBregmanDivergence(IDivergence):
    @abstractmethod
    def potential(self, x):
        """Evaluate a strictly convex function."""

    @abstractmethod
    def gradient(self, x):
        """Return the gradient at x."""
