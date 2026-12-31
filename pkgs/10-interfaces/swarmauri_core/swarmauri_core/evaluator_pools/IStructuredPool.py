from abc import ABC, abstractmethod
from collections.abc import Mapping
from typing import Protocol, TypeVar
from swarmauri_core.evaluator_results import ICheckResult, IEvaluationResult

T = TypeVar("T", contravariant=True)
S = TypeVar("S")
Result = ICheckResult | IEvaluationResult
Report = dict[str, dict[str, Result]]


class BoundEvaluator(Protocol[T]):
    def evaluate(self, subject: T, /) -> Result: ...


class IStructuredPool(ABC):
    @abstractmethod
    def evaluate_batch(
        self,
        subjects: Mapping[str, S],
        evaluators: Mapping[str, BoundEvaluator[S]],
    ) -> Report:
        pass

    @abstractmethod
    async def evaluate_batch_async(
        self,
        subjects: Mapping[str, S],
        evaluators: Mapping[str, BoundEvaluator[S]],
    ) -> Report:
        pass
