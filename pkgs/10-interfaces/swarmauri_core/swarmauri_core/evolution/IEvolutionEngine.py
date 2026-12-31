from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class IEvolutionEngine(ABC, Generic[Request, Response]):
    @abstractmethod
    def step(self, request: Request) -> Response:
        pass
