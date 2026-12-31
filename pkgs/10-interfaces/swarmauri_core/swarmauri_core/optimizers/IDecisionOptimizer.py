"""Typed decisions for interchangeable optimization policies."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

Request = TypeVar("Request", contravariant=True)
Decision = TypeVar("Decision", covariant=True)


class IDecisionOptimizer(ABC, Generic[Request, Decision]):
    """Select a decision from a complete request without executing work."""

    @abstractmethod
    def decide(self, request: Request) -> Decision:
        pass
