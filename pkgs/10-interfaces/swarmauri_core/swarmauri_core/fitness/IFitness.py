from typing import Protocol


class IFitness(Protocol):
    @property
    def feasible(self) -> bool: ...
    @property
    def utilities(self) -> tuple[float, ...]: ...
