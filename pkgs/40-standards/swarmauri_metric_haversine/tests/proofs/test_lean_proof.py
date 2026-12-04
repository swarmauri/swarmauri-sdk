from pathlib import Path

import pytest


@pytest.mark.lean_proof
def test_lean_proof_and_distributions(lean_proof, tmp_path):
    package = Path(__file__).resolve().parents[2]
    source = package / "swarmauri_metric_haversine" / "proofs" / "Metric.lean"
    project = package.parents[2] / "proofs" / "metrics"
    lean_proof.compile(
        project,
        source,
        theorems=(
            "SwarmauriProofs.sphericalDistance_axioms",
            "SwarmauriProofs.haversine_cosine",
            "SwarmauriProofs.coordinates_distance",
            "SwarmauriProofs.half_angle_arcsin",
        ),
    )
    lean_proof.assert_distributions(package, (source,), tmp_path)
