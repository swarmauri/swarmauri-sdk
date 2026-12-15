from pathlib import Path
import tomllib
import pytest

PACKAGE = Path(__file__).resolve().parents[2]
SOURCE = (
    PACKAGE / "swarmauri_pseudometric_wasserstein" / "proofs" / "Laws.lean"
)
CLAIMS = SOURCE.with_name("claims.toml")


@pytest.mark.lean_proof
def test_lean_proof(lean_proof, lean_project):
    claims = tomllib.loads(CLAIMS.read_text("utf-8"))["claim"]
    assert len(claims) == 7
    lean_proof.compile(
        lean_project,
        SOURCE,
        theorems=tuple(c["ProposedTheorem"] for c in claims),
    )


@pytest.mark.unit
def test_proof_distributions(lean_proof, tmp_path):
    lean_proof.assert_distributions(PACKAGE, (SOURCE, CLAIMS), tmp_path)
