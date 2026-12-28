from pathlib import Path
import tomllib

import pytest

PACKAGE = Path(__file__).resolve().parents[2]
SOURCE = (
    PACKAGE
    / "swarmauri_pseudometric_projectionpseudometricr2"
    / "proofs"
    / "Laws.lean"
)
CLAIMS = SOURCE.with_name("claims.toml")


@pytest.mark.lean_proof
def test_lean_proof(lean_proof, lean_project):
    claims = tomllib.loads(CLAIMS.read_text(encoding="utf8"))["claim"]
    names = tuple(row["ProposedTheorem"] for row in claims)
    lean_proof.compile(lean_project, SOURCE, theorems=names)


def test_proof_distributions(lean_proof, tmp_path):
    lean_proof.assert_distributions(PACKAGE, (SOURCE, CLAIMS), tmp_path)
