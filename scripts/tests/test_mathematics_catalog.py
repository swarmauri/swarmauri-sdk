"""Keep the mathematical refactor traceable even while proofs are open."""

from pathlib import Path
from collections import defaultdict
import csv
import json
import tomllib
from index_toml_contracts.layout import resolve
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
    # The historical Wasserstein target now has two domain-specific owners.
    for key, row in list(targets.items()):
        if row["Project"] == "swamauri-metric-wasserstein":
            family = "metric" if row["Contract"] == "M" else "pseudometric"
            owner = f"swarmauri_{family}_wasserstein"
            theorem = key.replace("swamauri_metric_wasserstein", owner)
            del targets[key]
            targets[theorem] = dict(
                row, Project=owner.replace("_", "-"), ProposedTheorem=theorem
            )
    originals = {r["Project"] for r in targets.values()}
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
        retired = (
            name.startswith("swarmauri-distance-")
            or name == "swamauri-metric-wasserstein"
        )
        path = (
            Path("pkgs/997_deprecated_pending_migration") / name.replace("-", "_")
            if retired
            else Path(row["path"])
        )
        project = tomllib.loads(
            (ROOT / path / "pyproject.toml").read_text(encoding="utf8")
        )["project"]
        assert project["name"].replace("_", "-") == name
        assert project.get("entry-points", {}) == ({} if retired else row["plugins"])


@pytest.mark.unit
def test_distance_retirement_and_canonical_discovery():
    with (PLAN / "sdk-43.csv").open(encoding="utf8") as stream:
        targets = {
            row["Project"]: row["CanonicalDistribution"]
            for row in csv.DictReader(stream)
            if row["Wave"] == "5"
        }
    assert len(targets) == 12
    index = resolve(tomllib.loads((ROOT / "index.toml").read_text(encoding="utf8")), ROOT)
    by_id = {entry["id"]: entry for entry in index["packages"]}
    assert {key for key in by_id if key.startswith("swarmauri-distance-")} == set(
        targets
    )
    for legacy, owner in targets.items():
        adapter = by_id[legacy]
        assert adapter["layer"] == "997_deprecated_pending_migration"
        assert owner in adapter["dependencies"]
        assert "swarmauri-standard" not in adapter["dependencies"]
        manifest = ROOT / adapter["path"] / "pyproject.toml"
        project = tomllib.loads(manifest.read_text(encoding="utf8"))["project"]
        assert not project.get("entry-points")
        deps = {dep.split(">")[0].replace("_", "-") for dep in project["dependencies"]}
        assert owner in deps
        assert "swarmauri-standard" not in deps
        provider = ROOT / by_id[owner]["path"] / "pyproject.toml"
        meta = tomllib.loads(provider.read_text(encoding="utf8"))["project"]
        family = owner.split("-")[1]
        group = {
            "metric": "metrics",
            "semimetric": "semimetrics",
            "similarity": "similarities",
        }[family]
        assert meta["entry-points"]["swarmauri." + group]
    kernel = ROOT / by_id["swarmauri-standard"]["path"] / "swarmauri_standard"
    assert not list((kernel / "distances").glob("*.py"))
