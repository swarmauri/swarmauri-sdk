"""Exercise the package selector used by change validation."""

import json
import tomllib
from pathlib import Path

import pytest

from scripts.package_ci import main, select_packages
from scripts.pypi_environment import ARCHIVED, PENDING


def test_catalog_packages_are_selectable():
    with (Path(__file__).parents[2] / "index.toml").open("rb") as catalog:
        packages = tomllib.load(catalog)["packages"]
    for package in packages:
        root = Path(package["path"])
        changes = f"{root.as_posix()}/pyproject.toml\0".encode()
        expected = (
            []
            if package["layer"] in ARCHIVED
            else [{"package_path": root.relative_to("pkgs").as_posix(), "tests": ""}]
        )
        assert select_packages([package], changes) == expected


def test_only_changed_code_once():
    packages = [
        {"path": f"pkgs/{layer}/example", "layer": layer}
        for layer in [PENDING, *ARCHIVED, "40-standards"]
    ]
    changes = [f"pkgs/{layer}/example/src/main.py" for layer in [PENDING, *ARCHIVED]]
    changes += [
        "pkgs/40-standards/example/README.md",
        "pkgs/40-standards/example/doc.rst",
        "pkgs/unknown/mod.py",
        "pkgs/pyproject.toml",
        changes[0],
    ]
    assert select_packages(packages, "\0".join(changes).encode()) == [
        {"package_path": f"{PENDING}/example", "tests": ""}
    ]


@pytest.mark.parametrize("size", [0, 256, 257, 512, 513, 811, 1024, 1025])
def test_matrix_capacity(size, monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GITHUB_OUTPUT", "output")
    roots = [f"40-standards/pkg{i:03}" for i in reversed(range(size))]
    Path("index.toml").write_text(
        "packages = [\n"
        + "".join(f'{{path="pkgs/{root}", layer="40-standards"}},\n' for root in roots)
        + "]"
    )
    Path("changed_files.bin").write_bytes(
        b"".join(f"pkgs/{root}/test.py\0".encode() for root in roots)
    )
    if size > 1024:
        with pytest.raises(SystemExit, match="More jobs"):
            main()
        assert not Path("output").exists()
        return
    main()
    outputs = dict(
        line.split("=", 1) for line in Path("output").read_text().splitlines()
    )
    expected = [{"package_path": root, "tests": ""} for root in sorted(roots)]
    assert json.loads(outputs["lint_members"]) == sorted(roots)
    assert json.loads(outputs["matrix"]) == expected[:256]
    assert json.loads(outputs["overflow_matrix"]) == expected[256:512]
    assert json.loads(outputs["matrix_3"]) == expected[512:768]
    assert json.loads(outputs["matrix_4"]) == expected[768:]


@pytest.mark.parametrize("ordinary", [0, 1, 3, 4, 40, 256])
def test_schedule_keeps_all_jobs_and_spreads_heavy_installs(monkeypatch, ordinary):
    from scripts import package_ci

    monkeypatch.setattr(package_ci, "LONG_JOBS", {"long": 500, "medium": 200})
    paths = [str(i) for i in range(ordinary)] + ["medium", "long"]
    entries = [{"package_path": name, "tests": name} for name in paths]
    result = package_ci.schedule(entries)
    assert result[0] is entries[-1]
    assert result[min(ordinary, 3) + 1] is entries[-2]
    assert sorted(map(id, result)) == sorted(map(id, entries))
    assert [e["package_path"] for e in entries] == paths
