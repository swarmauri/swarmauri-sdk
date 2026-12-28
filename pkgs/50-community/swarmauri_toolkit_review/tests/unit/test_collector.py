"""Exercise automatic observations and cross-revision comparisons."""

import pytest

from swarmauri_toolkit_review.service import invoke


def discover(root, **options):
    return invoke(root, "discover_quality", options)


@pytest.mark.unit
def test_observed_missingness_and_regression(tmp_path):
    (tmp_path / "pyproject.toml").write_text(
        '[project]\nname="demo"\nversion="2"\n'
        'classifiers=["Typing :: Typed"]\nreadme="guide.md"'
    )
    module = tmp_path / "src/demo"
    module.mkdir(parents=True)
    init = module / "__init__.py"
    init.write_text('raise Exception("never execute")\n__version__="2"')
    (tmp_path / "guide.md").write_text("intro")
    options = dict(align_version=True, require_typed=True)
    a = discover(tmp_path, **options)
    assert a["status"] == "blocked"
    assert a["actions"][0]["item"] == "src/demo/py.typed"
    assert a["measurements"]["missingness"] == 0.5
    assert a["revision"] == discover(tmp_path, **options)["revision"]
    (module / "py.typed").touch()
    init.write_text('__version__="1"')
    b = discover(tmp_path, **options)
    assert b["actions"][0]["item"] == "src/demo/__init__.py"
    assert b["revision"] != a["revision"]
    report = invoke(
        tmp_path,
        "evaluate_quality",
        {"snapshots": [a["snapshot"], b["snapshot"]]},
    )
    delta = report["comparisons"][0]["changes"]
    assert delta["improved"] == ["missingness:src/demo/py.typed"]
    assert delta["regressed"] == ["consistency:src/demo/__init__.py"]
    assert report["references"] == []
    init.write_text('__version__="2"')
    assert discover(tmp_path, **options)["status"] == "ready"


@pytest.mark.unit
def test_missing_inputs_and_unsupported_versions(tmp_path):
    assert discover(tmp_path)["status"] == "inspect"
    (tmp_path / "pyproject.toml").write_text('[project]\nname="demo"')
    assert discover(tmp_path)["unknown"]
    (tmp_path / "demo").mkdir()
    init = tmp_path / "demo/__init__.py"
    init.write_text("__version__ = get_version()")
    r = discover(tmp_path)
    assert r["unknown"] and not r.get("snapshot")
    init.write_text("if False:\n    __version__='0'")
    assert not discover(tmp_path)["actions"]
    init.write_text("def")
    assert discover(tmp_path)["status"] == "inspect"
    with pytest.raises(ValueError):
        discover(tmp_path, directory="..")


@pytest.mark.unit
def test_docs_unique_and_ambiguous(tmp_path):
    (tmp_path / "README.md").write_text("[old](old/spec.md)")
    (tmp_path / "spec.md").write_text("new")
    opts = dict(packages=[], links=["old/spec.md"], candidates=["spec.md"])
    r = discover(tmp_path, **opts)
    assert r["observations"][0]["proposal"] == "spec.md"
    (tmp_path / "v2").mkdir()
    (tmp_path / "v2/spec.md").write_text("v2")
    opts["candidates"].append("v2/spec.md")
    assert discover(tmp_path, **opts)["observations"][0]["proposal"] is None
    assert "actions" not in discover(tmp_path, evaluate=False, **opts)


@pytest.mark.unit
def test_lock_root_and_incomplete_scan(tmp_path):
    (tmp_path / "package.json").write_text('{"name":"web","version":"2"}')
    lock = tmp_path / "package-lock.json"
    lock.write_text('{"packages":{"":{"name":"web","version":"1"}}}')
    r = discover(tmp_path)
    assert r["status"] == "blocked"
    assert r["measurements"] == {"consistency": 0.5}
    lock.write_text('{"packages":{"":{"name":"web","version":"2"}}}')
    assert discover(tmp_path)["status"] == "ready"
    lock.write_text('{"x":1,"x":2}')
    assert discover(tmp_path)["status"] == "inspect"


@pytest.mark.unit
@pytest.mark.parametrize(
    "field",
    [
        "dependencies",
        "devDependencies",
        "peerDependencies",
        "optionalDependencies",
    ],
)
def test_npm_drift_by_package(tmp_path, field):
    import json

    node = {
        "name": "app",
        field: {"@org/lib": "private-url", "missing": "1", "same": "2"},
    }
    lock = {"name": "app", field: {"@org/lib": "1", "extra": "2", "same": "2"}}
    (tmp_path / "package.json").write_text(json.dumps(node))
    path = tmp_path / "package-lock.json"
    path.write_text(json.dumps({"packages": {"": lock}}))
    report = discover(tmp_path)
    assert report["status"] == "blocked"
    assert {a["item"] for a in report["actions"]} == {
        f"package-lock.json#{field}/{pkg}"
        for pkg in ("@org/lib", "missing", "extra")
    }
    assert "private-url" not in json.dumps(report)
    path.write_text(json.dumps({"packages": {"": node}}))
    assert discover(tmp_path)["status"] == "ready"


@pytest.mark.unit
@pytest.mark.parametrize("invalid", [[], None, {"a": 123}, {"": "1"}])
def test_invalid_npm_lock_needs_inspection(tmp_path, invalid):
    import json

    (tmp_path / "package.json").write_text('{"name":"app"}')
    (tmp_path / "package-lock.json").write_text(
        json.dumps(
            {"packages": {"": {"name": "app", "peerDependencies": invalid}}}
        )
    )
    report = discover(tmp_path)
    assert report["status"] == "inspect" and not report.get("snapshot")
