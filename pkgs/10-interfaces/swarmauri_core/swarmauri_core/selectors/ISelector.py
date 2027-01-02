from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class ISelector(ABC, Generic[Request, Response]):
    @abstractmethod
    def select(self, request: Request) -> Response:
        pass
