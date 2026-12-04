from pathlib import Path

import pytest


@pytest.mark.lean_proof
def test_lean_proof_and_distributions(lean_proof, tmp_path):
    package = Path(__file__).resolve().parents[2]
    source = package / "swarmauri_metric_angular" / "proofs" / "Metric.lean"
    project = package.parents[2] / "proofs" / "metrics"
    lean_proof.compile(
        project,
        source,
        theorems=("SwarmauriProofs.angular_axioms",),
    )
    lean_proof.assert_distributions(package, (source,), tmp_path)
