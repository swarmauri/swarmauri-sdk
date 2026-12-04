from pathlib import Path

import pytest


@pytest.mark.lean_proof
def test_lean_proof_and_distributions(lean_proof, tmp_path):
    package = Path(__file__).resolve().parents[2]
    source = package / "swarmauri_metric_hausdorff" / "proofs" / "Metric.lean"
    project = package.parents[2] / "proofs" / "metrics"
    lean_proof.compile(
        project,
        source,
        theorems=(
            "SwarmauriProofs.hausdorff_axioms",
            "SwarmauriProofs.finite_hausdorff_le_iff",
            "SwarmauriProofs.finiteHausdorffCost_eq",
        ),
    )
    lean_proof.assert_distributions(package, (source,), tmp_path)
