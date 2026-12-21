import pytest
from swarmauri_base.benchmarks import BenchmarkBase
from swarmauri.interface_registry import InterfaceRegistry


@pytest.mark.unit
def test_registered():
    assert (
        InterfaceRegistry.get_interface_for_resource("swarmauri.benchmarks")
        is BenchmarkBase
    )
