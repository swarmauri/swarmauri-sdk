from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Response = TypeVar("Response", covariant=True)


class IAnalyzerPool(ABC, Generic[Request, Response]):
    @abstractmethod
    def analyze(self, request: Request) -> Response:
        pass
