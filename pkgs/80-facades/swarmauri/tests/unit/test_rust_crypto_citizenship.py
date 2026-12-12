from importlib.metadata import EntryPoint

import pytest
from swarmauri_base.crypto.CryptoBase import CryptoBase

from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
@pytest.mark.parametrize("group", ["swarmauri.crypto", "swarmauri.cryptos"])
def test_rust_crypto_is_a_community_provider(group):
    entry = EntryPoint(
        name="RustCrypto",
        group=group,
        value="swarmauri_crypto_rust:RustCrypto",
    )
    assert PluginCitizenshipRegistry.is_second_class(entry)
    assert not PluginCitizenshipRegistry.is_first_class(entry)
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[f"{group}.RustCrypto"]
        == "swarmauri_crypto_rust.RustCrypto"
    )
    assert InterfaceRegistry.get_interface_for_resource(group) is CryptoBase
