import pytest
from swarmauri_base.distributions import DistributionBase
from swarmauri_core.distributions import IDistribution


@pytest.mark.unit
def test_resource():
    assert issubclass(DistributionBase, IDistribution)
    assert DistributionBase.model_fields["resource"].default == "Distribution"
