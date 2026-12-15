from abc import abstractmethod
from swarmauri_core.axioms import IDivergence


class IFDivergence(IDivergence):
    @abstractmethod
    def generator(self, ratio):
        """Return the convex generator at a density ratio."""
