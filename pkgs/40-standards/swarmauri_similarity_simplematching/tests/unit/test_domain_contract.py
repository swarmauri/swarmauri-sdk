import pytest
from swarmauri_similarity_simplematching import SimpleMatchingSimilarity
from swarmauri_core.similarities.IBinaryVectorSimilarity import (
    IBinaryVectorSimilarity,
)


@pytest.mark.unit
def test_domain_contract():
    op = SimpleMatchingSimilarity()
    assert isinstance(op, IBinaryVectorSimilarity)
    assert op.evaluate((True, False), (True, True)) == pytest.approx(0.5)
    assert op.evaluate((True, True), (True, False)) == pytest.approx(0.5)
