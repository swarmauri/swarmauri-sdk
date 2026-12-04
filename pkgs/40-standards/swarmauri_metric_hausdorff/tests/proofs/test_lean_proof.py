from pathlib import Path

import pytest


PACKAGE = Path(__file__).resolve().parents[2]
SOURCE = PACKAGE / "swarmauri_metric_hausdorff" / "proofs" / "Metric.lean"


@pytest.mark.lean_proof
def test_lean_proof(lean_proof, lean_project):
    lean_proof.compile(
        lean_project,
        SOURCE,
        theorems=(
            "SwarmauriProofs.hausdorff_axioms",
            "SwarmauriProofs.finite_hausdorff_le_iff",
            "SwarmauriProofs.finiteHausdorffCost_eq",
        ),
    )


def test_proof_distributions(lean_proof, tmp_path):
    lean_proof.assert_distributions(PACKAGE, (SOURCE,), tmp_path)
