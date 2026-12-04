from pathlib import Path

import pytest


PACKAGE = Path(__file__).resolve().parents[2]
SOURCE = PACKAGE / "swarmauri_metric_haversine" / "proofs" / "Metric.lean"


@pytest.mark.lean_proof
def test_lean_proof(lean_proof, lean_project):
    lean_proof.compile(
        lean_project,
        SOURCE,
        theorems=(
            "SwarmauriProofs.sphericalDistance_axioms",
            "SwarmauriProofs.haversine_cosine",
            "SwarmauriProofs.coordinates_distance",
            "SwarmauriProofs.half_angle_arcsin",
        ),
    )


def test_proof_distributions(lean_proof, tmp_path):
    lean_proof.assert_distributions(PACKAGE, (SOURCE,), tmp_path)
