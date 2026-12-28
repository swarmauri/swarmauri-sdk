import inspect
import pytest
from swarmauri_base.rate_limits.RateLimitBase import RateLimitBase
from swarmauri_base.service_registries.ServiceRegistryBase import (
    ServiceRegistryBase,
)


@pytest.mark.unit
def test_storage_and_algorithm_belong_to_providers():
    assert inspect.isabstract(RateLimitBase)
    assert inspect.isabstract(ServiceRegistryBase)
    assert "services" not in ServiceRegistryBase.model_fields
    assert "capacity" not in RateLimitBase.model_fields
    assert "_tokens" not in RateLimitBase.__private_attributes__
