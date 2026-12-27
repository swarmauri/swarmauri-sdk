from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry
from swarmauri_base.provenance import ProvenanceBase
import pytest


@pytest.mark.unit
def test_provenance_registry():
    assert (
        InterfaceRegistry.get_interface_for_resource("swarmauri.provenance")
        is ProvenanceBase
    )
    for name, provider in [
        ("jws", "JwsProvenance"),
        ("intoto", "InTotoProvenance"),
        ("slsa", "SlsaProvenance"),
        ("solid", "SolidProvenance"),
        ("vc", "VcProvenance"),
        ("w3c", "W3cProvenance"),
        ("c2pa", "C2paProvenance"),
    ]:
        assert (
            PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
                f"swarmauri.provenance.{provider}"
            ]
            == f"swarmauri_provenance_{name}.{provider}"
        )
