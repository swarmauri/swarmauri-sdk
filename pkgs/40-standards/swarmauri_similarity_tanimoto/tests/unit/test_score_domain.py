import pytest
from swarmauri_similarity_tanimoto import TanimotoSimilarity


@pytest.mark.unit
def test_signed_compatibility_and_scale():
    op = TanimotoSimilarity()
    assert op.similarity([1], [-1]) == pytest.approx(-1 / 3)
    assert op.similarities([1e200], [[2e200]]) == pytest.approx([2 / 3])
    with pytest.raises(ValueError):
        op.similarity([1], [float("nan")])
