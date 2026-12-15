from pathlib import Path
import tomllib

import pytest


PACKAGE = Path(__file__).resolve().parents[2]
SOURCE = (
    PACKAGE / "swarmauri_metric_discrete_frechet" / "proofs" / "Metric.lean"
)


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
            "SwarmauriProofs.discreteFrechet_axioms",
            "SwarmauriProofs.coupled_glue",
            "SwarmauriProofs.quotient_eq_iff_same_reduced",
        ),
    )


def test_proof_distributions(lean_proof, tmp_path):
    lean_proof.assert_distributions(
        PACKAGE, (SOURCE, SOURCE.with_name("claims.toml")), tmp_path
    )
