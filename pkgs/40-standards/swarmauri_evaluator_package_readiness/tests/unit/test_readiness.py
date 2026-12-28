from dataclasses import replace
import pytest
from swarmauri_evaluator_package_readiness import (
    REGISTRY,
    PackageReadinessEvaluator,
    PackageReview,
)


@pytest.fixture
def request_fixture(tmp_path):
    folder = tmp_path / "pkgs/demo"
    folder.mkdir(parents=True)
    (folder / "pyproject.toml").write_text(
        '[project]\nname="demo"\n[project.entry-points."swarmauri.agents"]\nDemo="demo:Demo"'
    )
    (folder / "demo.py").write_text("class Demo: pass")
    (tmp_path / "pkgs/pyproject.toml").write_text(
        '[tool.uv.workspace]\nmembers=["demo"]\n[tool.uv.sources]\ndemo={workspace=true}'
    )
    (tmp_path / "index.toml").write_text(
        '[[packages]]\nname="demo"\npath="pkgs/demo"'
    )
    for name in ("README.md", "NOTICE", "LICENSE"):
        (folder / name).touch()
    registry = tmp_path / REGISTRY
    registry.parent.mkdir(parents=True)
    registry.write_text("FIRST_CLASS_REGISTRY: dict = {}")
    return PackageReview(
        tmp_path,
        "pkgs/demo",
        require_tests=False,
        public={"swarmauri.agents.Demo": "demo:Demo"},
    )


@pytest.mark.unit
def test_registration_repair(request_fixture):
    ev = PackageReadinessEvaluator()
    before = ev.evaluate(request_fixture)
    assert before.verdict == "blocked"
    assert [row.criterion.id for row in before.children if row.finding] == [
        "registry:swarmauri.agents.Demo"
    ]
    assert (
        ev.evaluate(
            replace(
                request_fixture,
                public={},
                private=frozenset({"swarmauri.agents.Demo"}),
            )
        ).verdict
        == "ready"
    )
    (request_fixture.root / REGISTRY).write_text(
        'FIRST_CLASS_REGISTRY: dict = {"swarmauri.agents.Demo":"demo.Demo"}'
    )
    after = ev.evaluate(request_fixture)
    assert (
        after.verdict == "ready"
        and before.context.subject.revision != after.context.subject.revision
    )


@pytest.mark.unit
def test_stale_and_excluded(request_fixture):
    ev = PackageReadinessEvaluator()
    req = replace(
        request_fixture,
        excluded=True,
        require_readme_check=True,
        public={},
        private=frozenset({"swarmauri.agents.Demo"}),
    )
    (req.root / "index.toml").unlink()
    result = ev.evaluate(
        replace(
            req,
            evidence={
                "readme": {
                    "status": "pass",
                    "revision": "old",
                    "location": "report",
                    "package": "pkgs/demo",
                }
            },
        )
    )
    assert result.verdict == "indeterminate"
    assert all(r.criterion.id != "index" for r in result.children)


@pytest.mark.unit
def test_unavailable_and_escape(request_fixture):
    ev = PackageReadinessEvaluator()
    (request_fixture.root / REGISTRY).unlink()
    assert ev.evaluate(request_fixture).verdict == "indeterminate"
    with pytest.raises(ValueError):
        ev.evaluate(replace(request_fixture, package="../outside"))


@pytest.mark.unit
def test_inferred_mapping_is_advisory(request_fixture):
    result = PackageReadinessEvaluator().evaluate(
        replace(request_fixture, public={})
    )
    assert result.verdict == "ready"
    assert [
        row.finding.severity for row in result.children if row.finding
    ] == ["advisory"]


@pytest.mark.unit
def test_only_resolved_reexports_clear_readiness(request_fixture):
    req = replace(request_fixture, sdk=False)
    ev = PackageReadinessEvaluator()
    folder = req.root / req.package
    (folder / "demo.py").unlink()
    package = folder / "demo"
    package.mkdir()
    init = package / "__init__.py"
    init.write_text("from nonexistent_module import Demo")
    assert ev.evaluate(req).verdict == "indeterminate"
    init.write_text("from .impl import Example as Demo")
    impl = package / "impl.py"
    impl.write_text("from demo import Demo as Example")
    assert ev.evaluate(req).verdict == "indeterminate"
    impl.write_text("class Example: pass\ndel Example")
    assert ev.evaluate(req).verdict == "indeterminate"
    impl.write_text("class Example: pass")
    assert ev.evaluate(req).verdict == "ready"


@pytest.mark.unit
@pytest.mark.parametrize(
    "filename", ["inputs.csv", ".fixtures/payload.bin", "data.txt"]
)
def test_fixture_changes_expire_pytest_evidence(request_fixture, filename):
    req = replace(request_fixture, sdk=False, require_tests=True)
    ev = PackageReadinessEvaluator()
    tests = req.root / req.package / "tests"
    tests.mkdir()
    (tests / "test_demo.py").write_text("def test_demo(): pass")
    data = tests / filename
    data.parent.mkdir(exist_ok=True)
    data.write_text("before")
    revision = ev.evaluate(req).context.subject.revision
    req = replace(
        req,
        evidence={
            "pytest": dict(
                status="pass",
                package=req.package,
                revision=revision,
                location="ci",
            )
        },
    )
    assert ev.evaluate(req).verdict == "ready"
    data.write_text("after")
    assert ev.evaluate(req).verdict == "indeterminate"
