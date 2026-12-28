import pytest

from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
def test_openbao_is_community_signer():
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[
            "swarmauri.signings.OpenBaoSigner"
        ]
        == "swarmauri_signing_openbao.OpenBaoSigner"
    )
