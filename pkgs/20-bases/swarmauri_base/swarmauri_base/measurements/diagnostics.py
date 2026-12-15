"""Sample diagnostics for one operation and domain. These do not prove laws."""

from dataclasses import dataclass
from typing import Callable, Generic, TypeVar

X = TypeVar("X")


@dataclass(frozen=True)
class Diagnostics(Generic[X]):
    operation: Callable[[X, X], float]
    equal: Callable[[X, X], bool]

    def check_non_negativity(self, x: X, y: X) -> bool:
        return self.operation(x, y) >= 0

    def check_zero_diagonal(self, x: X) -> bool:
        return self.operation(x, x) == 0

    def check_separation(self, x: X, y: X) -> bool:
        return self.operation(x, y) != 0 or self.equal(x, y)

    def check_symmetry(self, x: X, y: X) -> bool:
        return self.operation(x, y) == self.operation(y, x)

    def check_triangle_inequality(self, x: X, y: X, z: X) -> bool:
        return self.operation(x, z) <= self.operation(x, y) + self.operation(
            y, z
        )

    def check_unit_diagonal(self, x: X) -> bool:
        return self.operation(x, x) == 1

    def check_unit_separation(self, x: X, y: X) -> bool:
        return self.operation(x, y) != 1 or self.equal(x, y)

    def check_bounds(self, x: X, y: X, lower: float, upper: float) -> bool:
        return lower <= self.operation(x, y) <= upper
