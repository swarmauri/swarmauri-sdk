"""Identities for aligned, fully observed binary outcomes."""

from dataclasses import dataclass
from math import log, sqrt


@dataclass(frozen=True)
class BinaryComparison:
    total: int
    mismatches: int

    def __post_init__(self):
        if (
            any(type(n) is not int for n in (self.total, self.mismatches))
            or self.total < 1
            or not 0 <= self.mismatches <= self.total
        ):
            raise ValueError("Invalid counts")

    @classmethod
    def from_vectors(cls, x, y):
        pairs = list(zip(x, y, strict=True))
        if any(v not in (0, 1) for pair in pairs for v in pair):
            raise ValueError("Expected binary observations")
        return cls(len(pairs), sum(a != b for a, b in pairs))

    @property
    def agreement(self):
        return 1 - self.js_bits

    @property
    def js_bits(self):
        return self.mismatches / self.total

    @property
    def js_nats(self):
        return self.js_bits * log(2)

    @property
    def euclidean(self):
        return sqrt(self.mismatches)
