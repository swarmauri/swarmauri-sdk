"""Bind legacy measurement calls without changing stored-value behavior."""

from dataclasses import dataclass
from typing import Callable, Generic, ParamSpec, TypeVar

Args = ParamSpec("Args")
Result = TypeVar("Result")


@dataclass(frozen=True)
class Evaluation(Generic[Args, Result]):
    operation: Callable[Args, Result]

    def evaluate(self, *args: Args.args, **kwargs: Args.kwargs) -> Result:
        return self.operation(*args, **kwargs)
