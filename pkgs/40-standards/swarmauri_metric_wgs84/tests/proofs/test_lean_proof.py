from pathlib import Path
import tomllib

import pytest


PACKAGE = Path(__file__).resolve().parents[2]
SOURCE = PACKAGE / "swarmauri_metric_wgs84" / "proofs" / "Metric.lean"


@pytest.mark.lean_proof
def test_lean_proof(lean_proof, lean_project):
    lean_proof.compile(
        lean_project,
        SOURCE,
        theorems=tuple(
            claim["ProposedTheorem"]
            for claim in tomllib.loads(
                SOURCE.with_name("claims.toml").read_text(encoding="utf8")
            )["claim"]
        )
        + (
            "SwarmauriWGS84.intrinsic_nonnegative",
            "SwarmauriWGS84.intrinsic_eq_zero",
            "SwarmauriWGS84.intrinsic_symmetric",
            "SwarmauriWGS84.intrinsic_triangle",
            "SwarmauriWGS84.geodesic_axioms",
        ),
    )


def test_proof_distributions(lean_proof, tmp_path):
    lean_proof.assert_distributions(
        PACKAGE, (SOURCE, SOURCE.with_name("claims.toml")), tmp_path
    )
