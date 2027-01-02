from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class IMutationStrategy(ABC, Generic[Request, Response]):
    @abstractmethod
    def generate(self, request: Request) -> Response:
        pass
