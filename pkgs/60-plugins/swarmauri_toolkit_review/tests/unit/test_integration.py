"""Coverage-aware integration checks across changing snapshots."""

import pytest
from swarmauri_toolkit_review.service import invoke
from swarmauri_toolkit_review import integration


def put(root, path, src):
    file = root / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(src)
    return file


def scan(root, focus, **kwargs):
    return invoke(
        root, "review_scope", {"discover": ".", "focus": focus, **kwargs}
    )


@pytest.mark.unit
def test_legacy_alias_and_incremental_index(tmp_path, monkeypatch):
    put(tmp_path, "lib/pyproject.toml", '[project]\nname="swarmauri-example"')
    entry = put(
        tmp_path,
        "lib/src/swarmauri_example/__init__.py",
        "from .thing import Thing",
    )
    app = put(
        tmp_path,
        "app.py",
        "from swarmauri_standard.things.Thing import Thing as T",
    )
    result = scan(tmp_path, "migration")
    assert result["route"] == "review"
    assert result["leads"][0]["alias"] == "T"
    assert result["leads"][0]["expected"] == ["swarmauri_example"]
    original = integration._facts
    calls = []

    def count(path, data):
        calls.append(path)
        return original(path, data)

    monkeypatch.setattr(integration, "_facts", count)
    assert scan(tmp_path, "migration") == result
    assert not calls
    entry.write_text("from .thing import Alternative")
    assert scan(tmp_path, "migration")["route"] == "inspect"
    assert len(calls) == 1
    entry.unlink()
    assert not scan(tmp_path, "migration")["leads"]
    app.write_text("from swarmauri_example import Thing as T")
    assert scan(tmp_path, "migration")["coverage"] == "no_action"


@pytest.mark.unit
def test_ambiguous_exports(tmp_path):
    for label in ("first", "second"):
        put(
            tmp_path,
            f"{label}/pyproject.toml",
            f'[project]\nname="swarmauri_{label}"',
        )
        put(
            tmp_path,
            f"{label}/swarmauri_{label}/__init__.py",
            "from .legacy import Thing",
        )
    put(
        tmp_path,
        "sample.py",
        "from swarmauri_standard.orig.Thing import Thing",
    )
    assert scan(tmp_path, "migration")["unresolved_count"] == 1


@pytest.mark.unit
def test_workspace_resolution(tmp_path):
    root = put(
        tmp_path, "pyproject.toml", '[tool.uv.workspace]\nmembers=["pkgs/*"]'
    )
    put(tmp_path, "pkgs/lib/pyproject.toml", '[project]\nname="example-lib"')
    app = put(
        tmp_path,
        "pkgs/app/pyproject.toml",
        "[tool.uv.sources]\nexample_lib={workspace=true}",
    )
    assert not scan(tmp_path, "dependencies")["leads"]
    root.write_text(
        '[tool.uv.workspace]\nmembers=["pkgs/*"]\nexclude=["pkgs/app"]'
    )
    result = scan(tmp_path, "dependencies")
    assert result["leads"][0]["expected"] == "../lib"
    root.unlink()
    assert scan(tmp_path, "dependencies")["route"] == "inspect"
    assert (
        scan(
            tmp_path,
            "dependencies",
            consumer="pkgs/app/pyproject.toml",
            standalone=True,
        )["route"]
        == "review"
    )
    app.write_text('[tool.uv.sources]\nexample_lib={path="../moved"}')
    assert scan(tmp_path, "dependencies")["leads"][0]["expected"] == "../lib"
    app.write_text('[tool.uv.sources]\nexample_lib={path="../lib"}')
    assert not scan(tmp_path, "dependencies")["leads"]


@pytest.mark.unit
def test_focus_boundaries(tmp_path):
    for kwargs in (
        {"standalone": True},
        {"consumer": "../pyproject.toml"},
        {"symbol": "Item"},
    ):
        with pytest.raises(ValueError):
            scan(tmp_path, "dependencies", **kwargs)
    put(tmp_path, "pyproject.toml", "[invalid")
    assert scan(tmp_path, "dependencies")["route"] == "inspect"


@pytest.mark.unit
def test_editable_brief_preserves_exempt_sources(tmp_path):
    put(tmp_path, "lib/pyproject.toml", '[project]\nname="lib"')
    put(tmp_path, "third/pyproject.toml", '[project]\nname="third"')
    path = put(
        tmp_path,
        "app/pyproject.toml",
        '[tool.uv.sources]\nlib={path="../lib"}\nthird={path="../third"}',
    )
    opts = {"consumer": "app/pyproject.toml", "brief": True}
    assert scan(tmp_path, "dependencies", **opts)["brief"] is None
    plan = scan(tmp_path, "dependencies", editable=["lib"], **opts)["brief"]
    assert plan == {
        "proposed": {"lib": "../lib"},
        "sites": {"app/pyproject.toml": [2]},
        "references": ["lib/pyproject.toml"],
    }
    path.write_text('[tool.uv.sources]\nlib={path="../lib",editable=true}')
    assert (
        scan(tmp_path, "dependencies", editable=["*"], **opts)["brief"] is None
    )


@pytest.mark.unit
def test_brief_partial_coverage_and_alias(tmp_path):
    put(tmp_path, "lib/pyproject.toml", '[project]\nname="swarmauri_thing"')
    put(
        tmp_path, "lib/swarmauri_thing/__init__.py", "from .thing import Thing"
    )
    for file in ("a.py", "b.py"):
        put(
            tmp_path,
            file,
            "from swarmauri_standard.test.Thing import Thing as T",
        )
    assert scan(tmp_path, "migration", brief=True, limit=1)["brief"] is None
    result = scan(tmp_path, "migration", brief=True)
    assert result["brief"]["proposed"] == {
        "a.py": "swarmauri_thing",
        "b.py": "swarmauri_thing",
    }
    assert result["brief"]["references"] == ["lib/swarmauri_thing/__init__.py"]


@pytest.mark.unit
def test_brief_registry_target(tmp_path):
    put(
        tmp_path,
        "lib/pyproject.toml",
        '[project.entry-points."swarmauri.tools"]\nTool="pkg:Tool"',
    )
    put(
        tmp_path,
        "plugin_citizenship_registry.py",
        'FIRST_CLASS_REGISTRY={"swarmauri.tools.Tool":"old.Tool"}',
    )
    result = scan(tmp_path, "discovery", brief=True, require_public=True)
    assert result["brief"]["proposed"] == {"swarmauri.tools.Tool": "pkg.Tool"}

    put(
        tmp_path,
        "plugin_citizenship_registry.py",
        'FIRST_CLASS_REGISTRY={"swarmauri.tools.Tool":"pkg.Tool"}',
    )

    def check():
        return scan(tmp_path, "discovery", brief=True, require_public=True)

    assert check()["route"] == "inspect"
    put(tmp_path, "lib/pkg/__init__.py", "from .tool import Tool")
    assert check()["route"] == "confirm"
    assert (
        check()["brief"]["confirmation"]["matches"][0]["target"] == "pkg.Tool"
    )
    put(tmp_path, "broken.py", "def")
    assert check()["route"] == "inspect"


@pytest.mark.unit
def test_confirm_named_import(tmp_path):
    put(tmp_path, "lib/pyproject.toml", '[project]\nname="swarmauri_thing"')
    put(
        tmp_path, "lib/swarmauri_thing/__init__.py", "from .thing import Thing"
    )

    def check():
        return scan(tmp_path, "migration", brief=True, symbol="Thing")

    assert check()["route"] == "inspect"
    put(tmp_path, "a.py", "from swarmauri_thing import Thing")
    assert check()["brief"]["confirmation"]["references"] == ["a.py:1"]
    put(tmp_path, "b.py", "from swarmauri_other import Thing")
    assert check()["route"] == "inspect"
