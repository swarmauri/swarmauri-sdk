from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class IMutator(ABC, Generic[Request, Response]):
    @abstractmethod
    def mutate(self, request: Request) -> Response:
        pass
