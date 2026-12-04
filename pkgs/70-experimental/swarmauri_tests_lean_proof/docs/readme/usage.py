from pathlib import Path

import pytest


@pytest.mark.lean_proof
def test_metric_axioms(lean_proof, tmp_path):
    package = Path(__file__).resolve().parent
    source = package / "example_metric" / "proofs" / "Metric.lean"
    lean_proof.compile(
        package / "lean",
        source,
        theorems=("ExampleMetric.metric_axioms",),
    )
    lean_proof.assert_distributions(package, (source,), tmp_path)
