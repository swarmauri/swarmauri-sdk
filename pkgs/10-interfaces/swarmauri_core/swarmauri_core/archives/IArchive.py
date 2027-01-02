from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class IArchive(ABC, Generic[Request, Response]):
    @abstractmethod
    def update(self, request: Request) -> Response:
        pass
