import pytest
from swarmauri_divergence_jensen_shannon import JensenShannonDivergence
from swarmauri_core.divergences.IProbabilityDivergence import (
    IProbabilityDivergence,
)


@pytest.mark.unit
def test_domain_contract():
    op = JensenShannonDivergence()
    assert isinstance(op, IProbabilityDivergence)
    assert op.evaluate((0.0, 1.0), (1.0, 0.0)) == pytest.approx(
        0.6931471805599453
    )
    assert op.evaluate((1.0, 0.0), (0.0, 1.0)) == pytest.approx(
        0.6931471805599453
    )
