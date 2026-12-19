from itertools import product
from math import log, dist
import pytest
from swarmauri_base.measurements.binary import BinaryComparison
from swarmauri_base.measurements.information import entropy


@pytest.mark.unit
def test_equivalence():
    for a, b in product(product((0, 1), repeat=3), repeat=2):
        row = BinaryComparison.from_vectors(a, b)
        assert row.euclidean == dist(a, b)
        assert row.js_bits == pytest.approx(1 - row.agreement)
        js = (
            sum(entropy([(x + y) / 2, 1 - (x + y) / 2]) for x, y in zip(a, b))
            / 3
        )
        assert row.js_nats == pytest.approx(js * log(2))
    with pytest.raises(ValueError):
        BinaryComparison.from_vectors([None], [1])
