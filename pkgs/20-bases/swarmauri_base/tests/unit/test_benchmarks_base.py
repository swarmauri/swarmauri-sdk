import pytest
from swarmauri_base.benchmarks import BenchmarkBase
from swarmauri_core.benchmarks import IBenchmark


@pytest.mark.unit
def test_resource():
    assert issubclass(BenchmarkBase, IBenchmark)
    assert BenchmarkBase.model_fields["resource"].default == "Benchmark"
