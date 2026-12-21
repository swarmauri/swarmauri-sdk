"""Embedding batches preserve input order and vector dimension."""

from abc import abstractmethod
from dataclasses import dataclass
from math import isfinite
from .IModel import IModel
from swarmauri_core.measurements.types import RealVector


@dataclass(frozen=True)
class EmbeddingRequest:
    texts: tuple[str, ...]

    def __post_init__(self):
        if (
            not isinstance(self.texts, tuple)
            or not self.texts
            or any(not isinstance(t, str) for t in self.texts)
        ):
            raise ValueError("Expected a nonempty tuple of texts")


@dataclass(frozen=True)
class EmbeddingResult:
    vectors: tuple[RealVector, ...]

    def __post_init__(self):
        if (
            not self.vectors
            or not self.vectors[0]
            or len({len(row) for row in self.vectors}) != 1
            or not all(isfinite(x) for row in self.vectors for x in row)
        ):
            raise ValueError("Expected aligned nonempty finite vectors")


class IEmbeddingModel(IModel):
    @abstractmethod
    def embed(self, request: EmbeddingRequest) -> EmbeddingResult: ...
