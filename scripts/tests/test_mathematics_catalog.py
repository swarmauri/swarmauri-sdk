"""Keep the mathematical refactor traceable even while proofs are open."""

from pathlib import Path
from collections import defaultdict
import csv
import json
import tomllib
import pytest

ROOT = Path(__file__).resolve().parents[2]
PLAN = ROOT / "docs/mathematics"


@pytest.mark.unit
def test_contract_coverage(monkeypatch):
    monkeypatch.syspath_prepend(str(ROOT / "pkgs/10-interfaces/swarmauri_core"))
    from swarmauri_core.axioms import CONTRACTS

    with (PLAN / "sdk-claims.csv").open(encoding="utf8") as stream:
        claims = list(csv.DictReader(stream))
    targets = {row["ProposedTheorem"]: row for row in claims}
    assert len(targets) == len(claims)
    with (PLAN / "sdk-43.csv").open(encoding="utf8") as stream:
        replacements = {
            row["CanonicalDistribution"]: row["Project"]
            for row in csv.DictReader(stream)
            if row["Wave"] == "5"
        }
    originals = {r["Project"] for r in claims}
    new = set(replacements) - originals
    assert len(new) == 5
    for owner in new:
        legacy = replacements[owner]
        code = "M" if "-metric-" in owner else "D"
        for row in claims:
            if row["Project"] == legacy and row["Contract"] == code:
                theorem = row["ProposedTheorem"].replace(
                    legacy.replace("-", "_"), owner.replace("-", "_")
                )
                targets[theorem] = dict(row, Project=owner, ProposedTheorem=theorem)
    groups = defaultdict(set)
    actual = {}
    for path in (ROOT / "pkgs").glob("*/*/*/proofs/claims.toml"):
        data = tomllib.loads(path.read_text(encoding="utf8"))
        package = path.parents[2]
        meta = tomllib.loads((package / "pyproject.toml").read_text(encoding="utf8"))[
            "project"
        ]
        assert data["project"] == meta["name"].replace("_", "-")
        for row in data["claim"]:
            key = row["ProposedTheorem"]
            assert key not in actual
            actual[key] = dict(row, Project=data["project"])
            groups[
                data["project"],
                row["Operation"],
                row["Domain"].removesuffix(" in symmetric mode only"),
                row["Contract"],
            ].add(row["Property"])
    assert actual == {
        key: {k: v for k, v in row.items() if k != "Status"}
        for key, row in targets.items()
    }
    for (*_, code), props in groups.items():
        assert props == CONTRACTS[code]
    assert {g[0] for g in groups} == originals | new
    with (PLAN / "model-evidence.csv").open(encoding="utf8") as stream:
        evidence = list(csv.DictReader(stream))
    assert len(evidence) == len(actual)
    assert {row["Model theorem or related aggregate"] for row in evidence} == set(
        actual
    )
    for row in evidence:
        theorem = row["Model theorem or related aggregate"]
        assert row["Distribution"] == actual[theorem]["Project"]
        for field in ("Operation", "Domain", "Property", "Contract"):
            assert row[field] == actual[theorem][field]
        assert (ROOT / row["Lean source"]).is_file()
        assert (ROOT / row["Provider tests"]).is_file()


@pytest.mark.unit
def test_baseline_entry_points():
    snapshot = json.loads((PLAN / "baseline.json").read_text(encoding="utf8"))
    for name, row in snapshot.items():
        project = tomllib.loads(
            (ROOT / row["path"] / "pyproject.toml").read_text(encoding="utf8")
        )["project"]
        assert project["name"].replace("_", "-") == name
        assert project.get("entry-points", {}) == row["plugins"]
