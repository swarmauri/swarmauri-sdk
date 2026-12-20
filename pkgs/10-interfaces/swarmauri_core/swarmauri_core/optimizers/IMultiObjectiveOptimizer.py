"""Benefit coordinates are maximized. Ties preserve input order."""

from abc import abstractmethod
from collections.abc import Mapping, Sequence
from .IOptimizer import IOptimizer

CandidateSet = Mapping[str, Sequence[float]]
ParetoFrontier = tuple[str, ...]


class IMultiObjectiveOptimizer(IOptimizer):
    @abstractmethod
    def optimize(
        self, candidates: CandidateSet, **constraints: object
    ) -> ParetoFrontier:
        """Return the identities of all nondominated candidates."""
