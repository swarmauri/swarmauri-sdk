from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class ITerminationCriterion(ABC, Generic[Request, Response]):
    @abstractmethod
    def stop(self, request: Request) -> Response:
        pass
