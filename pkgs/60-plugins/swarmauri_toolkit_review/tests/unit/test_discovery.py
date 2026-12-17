"""Static evidence must be scoped, current and explicitly partial."""

import os
import subprocess

import pytest
from swarmauri_toolkit_review.service import invoke


def scan(root, **kwargs):
    return invoke(root, "review_scope", {"discover": ".", **kwargs})


def fixture(root):
    module = root / "src" / "sample"
    module.mkdir(parents=True)
    (root / "pyproject.toml").write_text(
        '[project.entry-points."swarmauri.services"]\nServe="sample:Serve"'
    )
    (module / "__init__.py").write_text("from .service import Serve")
    (module / "service.py").write_text(
        "class Serve:\n def status(self): return 200"
    )
    return module


@pytest.mark.unit
def test_cross_package_leads(tmp_path):
    fixture(tmp_path)
    (tmp_path / "plugin_citizenship_registry.py").write_text(
        "class Registry:\n FIRST_CLASS_REGISTRY: dict="
        '{"swarmauri.services.Serve":"sample.Old"}'
    )
    (tmp_path / "client.py").write_text(
        "from sample import Deprecated as Serve"
    )
    (tmp_path / "test_service.py").write_text("""from sample import Serve as S
def test_service():
    assert registry["old"] is S
    assert S().status() == 404
    assert S is not registry["other"]
def test_call():
    S()
""")
    result = scan(tmp_path)
    assert {lead["kind"] for lead in result["leads"]} == {
        "consumer_import",
        "assertion_key",
        "assertion_literal",
        "unverified_behavior",
        "registry_target",
    }
    assert scan(tmp_path, limit=1)["omitted"] == 4
    assert result["providers"] == 1
    assert (
        next(
            lead
            for lead in result["leads"]
            if lead["kind"] == "assertion_literal"
        )["expected"]
        == 200
    )


@pytest.mark.unit
def test_partial_dynamic_and_confined(tmp_path):
    module = fixture(tmp_path)
    (module / "__init__.py").write_text("def __getattr__(name): return None")
    (tmp_path / "example.py").write_text("from sample import Generated")
    (tmp_path / "broken.py").write_text("if")
    result = scan(tmp_path)
    assert result["unparsed"] == ["broken.py"]
    assert not result["leads"]
    for params in (
        {"discover": ".."},
        {"packages": ["x"]},
        {"discover": "absent"},
        {"base": "HEAD"},
    ):
        with pytest.raises(ValueError):
            scan(tmp_path, **params)


@pytest.mark.unit
def test_assertions_preserve_negative_checks_and_aliases(tmp_path):
    module = fixture(tmp_path)
    (tmp_path / "test_valid.py").write_text("""from sample import Serve as S
def test_service():
    assert S is registry["swarmauri.services.Serve"]
    assert S().status() != 404
    assert S is not registry["unused"]
""")
    assert not scan(tmp_path)["leads"]
    (module / "__init__.py").write_text("from .service import Serve as Other")
    assert {x["kind"] for x in scan(tmp_path)["leads"]} == {
        "consumer_import",
        "entry_export",
    }


@pytest.mark.unit
def test_fresh_content_on_repeated_calls(tmp_path):
    fixture(tmp_path)
    source = tmp_path / "test_status.py"
    source.write_text(
        "from sample import Serve\n"
        "def test_x():\n assert Serve().status()==404"
    )
    first = scan(tmp_path)
    assert first["leads"][0]["kind"] == "assertion_literal"
    first["leads"].clear()
    assert len(scan(tmp_path)["leads"]) == 1
    source.write_text(
        "from sample import Serve\n"
        "def test_x():\n assert Serve().status()==200"
    )
    assert not scan(tmp_path)["leads"]
    source.write_text(
        "from sample import Serve\ndef test_x():\n _assert_status(Serve())"
    )
    assert not scan(tmp_path)["leads"]
    source.unlink()
    assert scan(tmp_path)["files"] == 3


@pytest.mark.unit
def test_discovery_skips_symlinks(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    other = tmp_path / "other"
    other.mkdir()
    (other / "bad.py").write_text("def")
    if os.name == "nt":
        subprocess.run(
            [
                "powershell.exe",
                "-NoProfile",
                "-Command",
                "New-Item -ItemType Junction -Path external "
                " -Target (Resolve-Path ../other).Path",
            ],
            cwd=root,
            check=True,
        )
        assert (root / "external" / "bad.py").exists()
    else:
        (root / "external").symlink_to(other, target_is_directory=True)
        (root / "example.py").symlink_to(other / "bad.py")
    assert scan(root)["files"] == 0


@pytest.mark.unit
def test_missing_mapping_requires_explicit_public_scope(tmp_path):
    fixture(tmp_path)
    registry = tmp_path / "plugin_citizenship_registry.py"
    registry.write_text("FIRST_CLASS_REGISTRY={}")
    assert not scan(tmp_path)["leads"]
    leads = scan(tmp_path, require_public=True)["leads"]
    assert leads[0]["kind"] == "missing_mapping"
    assert leads[0]["expected"] == {"swarmauri.services.Serve": "sample.Serve"}
    assert not scan(tmp_path)["leads"]
    registry.write_text("FIRST_CLASS_REGISTRY={**dynamic}")
    with pytest.raises(ValueError):
        scan(tmp_path, require_public=True)
