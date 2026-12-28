import pytest
from swarmauri_base.models.ModelBase import ModelBase
from swarmauri_provider_openrouter.OpenRouterProvider import OpenRouterProvider


@pytest.mark.unit
def test_model_preserves_provider_without_credentials():
    provider = OpenRouterProvider(app_name="roundtrip", api_key="do-not-emit")
    model = ModelBase(capabilities={}, provider=provider)
    encoded = model.model_dump_json()
    assert "do-not-emit" not in encoded
    restored = ModelBase.model_validate_json(encoded)
    assert isinstance(restored.provider, OpenRouterProvider)
    assert restored.provider.app_name == "roundtrip"
    assert restored.provider.api_key is None
