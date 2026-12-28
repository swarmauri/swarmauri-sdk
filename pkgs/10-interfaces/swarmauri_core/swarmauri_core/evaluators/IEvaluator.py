"""Shared subject and output contract for evaluators."""

from abc import ABC, abstractmethod
from typing import Generic, Protocol, TypeVar, runtime_checkable

Subject = TypeVar("Subject")
Result = TypeVar("Result")


@runtime_checkable
class SourceFiles(Protocol):
    def get_source_files(self) -> dict[str, str]: ...


class IEvaluator(ABC, Generic[Subject, Result]):
    @abstractmethod
    def evaluate(self, subject: Subject, **kwargs) -> Result:
        """Evaluate the supplied subject without mutating it."""
