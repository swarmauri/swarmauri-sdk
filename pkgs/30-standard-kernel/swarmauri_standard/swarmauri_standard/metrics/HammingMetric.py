"""Keep Standard's sequence and mixed-result contracts on the shared metric."""

from collections.abc import Sequence

from swarmauri_metric_hamming.HammingMetric import (
    HammingMetric as StandaloneHamming,
)


class HammingMetric(StandaloneHamming):
    def _normalise_single(self, value):
        # Preserve the legacy distinction between "1" and 1, including
        # inside collections. The standalone metric accepts numeric strings.
        return list(value)

    def distance(self, x, y):
        if not isinstance(x, Sequence) or not isinstance(y, Sequence):
            raise TypeError("Inputs must be sequences")
        if len(x) != len(y):
            raise ValueError(
                f"Sequences must have equal length: {len(x)} != {len(y)}"
            )
        return super().distance(x, y)

    def distances(self, x, y):
        if isinstance(x, Sequence) and isinstance(y, Sequence) and x and y:
            left = isinstance(x[0], Sequence)
            right = isinstance(y[0], Sequence)
            if left and right:
                return [[self.distance(a, b) for b in y] for a in x]
            if left and not right:
                return [self.distance(row, y) for row in x]
            if right and not left:
                return [self.distance(x, row) for row in y]
        return super().distances(x, y)
