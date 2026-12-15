"""Explicit proof gate for the mathematical package catalog."""

from pathlib import Path
import re
import tomllib
import pytest

pytest.importorskip("swarmauri_tests_lean_proof")

ROOT = Path(__file__).resolve().parents[2]
SOURCES = sorted((ROOT / "pkgs").glob("*/*/*/proofs/*.lean"))
LIB = (
    ROOT
    / "pkgs/95-tests/swarmauri_tests_lean_proof/swarmauri_tests_lean_proof/lean/Contracts.lean"
)


@pytest.mark.lean_proof
@pytest.mark.parametrize(
    "source", [LIB, *SOURCES], ids=lambda p: p.relative_to(ROOT).as_posix()
)
def test_package_proof(lean_proof, lean_project, source):
    code = source.read_text(encoding="utf8")
    if source == LIB:
        names = ("Swarmauri.pullback",)
    elif (
        source.name == "Laws.lean"
        or source.parent.parent.name == "swarmauri_metric_absolutevalue"
    ):
        claims = tomllib.loads(
            source.with_name("claims.toml").read_text(encoding="utf8")
        )
        names = tuple(x["ProposedTheorem"] for x in claims["claim"])
    else:
        # Existing packages own explicit lists of fully qualified audits.
        test = source.parents[2] / "tests/proofs/test_lean_proof.py"
        names = tuple(
            re.findall(
                r'"(Swarmauri(?:Proofs|WGS84)[.][^"]+)"',
                test.read_text(encoding="utf8"),
            )
        )
    assert names and "#print axioms" in code
    lean_proof.compile(lean_project, source, theorems=names)
