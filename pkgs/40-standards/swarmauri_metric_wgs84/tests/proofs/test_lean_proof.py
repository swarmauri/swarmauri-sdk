from pathlib import Path

import pytest


@pytest.mark.lean_proof
def test_lean_proof_and_distributions(lean_proof, tmp_path):
    package = Path(__file__).resolve().parents[2]
    source = package / "swarmauri_metric_wgs84" / "proofs" / "Metric.lean"
    project = package.parents[2] / "proofs" / "metrics"
    lean_proof.compile(
        project,
        source,
        theorems=(
            "SwarmauriWGS84.intrinsic_nonnegative",
            "SwarmauriWGS84.intrinsic_eq_zero",
            "SwarmauriWGS84.intrinsic_symmetric",
            "SwarmauriWGS84.intrinsic_triangle",
            "SwarmauriWGS84.geodesic_axioms",
        ),
    )
    lean_proof.assert_distributions(package, (source,), tmp_path)
