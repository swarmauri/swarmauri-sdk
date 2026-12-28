"""Embedding batches preserve input order and vector dimension."""

from abc import ABC, abstractmethod


from .IModel import IModel
from swarmauri_core.measurements.types import RealVector


class IEmbeddingRequest(ABC):
    texts: tuple[str, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IEmbeddingResult(ABC):
    vectors: tuple[RealVector, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IEmbeddingModel(IModel):
    @abstractmethod
    def embed(self, request: IEmbeddingRequest) -> IEmbeddingResult: ...
