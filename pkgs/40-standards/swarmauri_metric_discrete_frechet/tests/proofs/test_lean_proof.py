from pathlib import Path

import pytest


@pytest.mark.lean_proof
def test_lean_proof_and_distributions(lean_proof, tmp_path):
    package = Path(__file__).resolve().parents[2]
    source = (
        package
        / "swarmauri_metric_discrete_frechet"
        / "proofs"
        / "Metric.lean"
    )
    project = package.parents[2] / "proofs" / "metrics"
    lean_proof.compile(
        project,
        source,
        theorems=(
            "SwarmauriProofs.discreteFrechet_axioms",
            "SwarmauriProofs.coupled_glue",
            "SwarmauriProofs.quotient_eq_iff_same_reduced",
        ),
    )
    lean_proof.assert_distributions(package, (source,), tmp_path)
