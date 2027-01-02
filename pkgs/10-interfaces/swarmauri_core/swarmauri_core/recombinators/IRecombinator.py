from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class IRecombinator(ABC, Generic[Request, Response]):
    @abstractmethod
    def combine(self, request: Request) -> Response:
        pass
