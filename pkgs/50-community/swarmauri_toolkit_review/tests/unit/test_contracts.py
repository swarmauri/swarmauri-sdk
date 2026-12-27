"""Python public API audit evidence."""

from hashlib import sha256
import pytest
from swarmauri_toolkit_review.service import invoke


@pytest.mark.unit
def test_discover_unpacked_and_deleted_exports(tmp_path):
    options = sample(tmp_path)
    path = tmp_path / "demo/__init__.py"
    path.write_text(
        "Example, [old, *rest] = 1, [2, 3]\n"
        "del (old, Example)\n"
        "Example = 4\n"
        "__all__ = ['Example', 'rest', 'old']\n"
        "raise RuntimeError('never execute the reviewed module')"
    )
    options["receipts"] = {}
    result = invoke(tmp_path, "discover_quality", options)
    assert [
        a["item"] for a in result["actions"] if a["category"] == "correctness"
    ] == ["demo/__init__.py#old"]


@pytest.mark.unit
def test_binding_targets_do_not_bind_container_or_key():
    import ast
    from swarmauri_toolkit_review.contracts import bound_names

    tree = ast.parse(
        "a, obj.attr, values[key] = items\ndel a\nb: str\nc: int = 2"
    )
    assert bound_names(tree) == {"c"}


def sample(root):
    (root / "pyproject.toml").write_text(
        '[project]\nname="demo"\nversion="1"\nreadme="guide.md"'
    )
    (root / "guide.md").write_text("```python\nfrom demo import Example\n```")
    init = "demo/__init__.py"
    for prefix in ("base", "."):
        f = root / prefix / init
        f.parent.mkdir(parents=True)
        f.write_text('Example = 1\n__all__=["Example"]\n__version__="1"')
    return dict(
        audit_api=True,
        reference="base",
        as_of=100,
        max_age_seconds=10,
        receipts={
            init: dict(
                sha256=sha256(f.read_bytes()).hexdigest(),
                passed=True,
                independent=True,
                observed_at=90,
            )
        },
    )


@pytest.mark.unit
def test_audit(tmp_path):
    options = sample(tmp_path)
    clean = invoke(tmp_path, "discover_quality", options)
    assert len(clean["quality"]) == 9 and set(clean["quality"].values()) == {1}
    assert not clean["unmeasured"]
    (tmp_path / "demo/__init__.py").write_text(
        '__all__=["Other","Other"]\n__version__="2"'
    )
    report = invoke(tmp_path, "discover_quality", options)
    assert report["status"] == "inspect"
    assert set(report["unmeasured"]) == {"freshness", "verifiability"}
    assert {a["category"] for a in report["actions"]} == {
        "coverage",
        "correctness",
        "redundancy",
        "drift",
        "consistency",
    }


@pytest.mark.unit
def test_expiry(tmp_path):
    options = sample(tmp_path)
    options["as_of"] = 101
    options["receipts"]["demo/__init__.py"]["independent"] = False
    report = invoke(tmp_path, "discover_quality", options)
    assert (
        report["quality"]["freshness"]
        == report["quality"]["verifiability"]
        == 0
    )
    assert report["status"] == "blocked"


@pytest.mark.unit
def test_dynamic(tmp_path):
    options = sample(tmp_path)
    (tmp_path / "demo/__init__.py").write_text(
        '__all__=[]\n__all__.append("x")\nraise RuntimeError'
    )
    report = invoke(tmp_path, "discover_quality", options)
    assert report["status"] == "inspect" and "drift" in report["unmeasured"]


@pytest.mark.unit
def test_signature_comparison(tmp_path):
    (tmp_path / "base").mkdir()
    (tmp_path / "base/api.py").write_text("class A:\n def f(self,x): return 1")
    options = dict(
        packages=[], audit_api=True, reference="base", modules=["api.py"]
    )
    path = tmp_path / "api.py"
    path.write_text("class A:\n def f(self,x): return 2")
    assert not invoke(tmp_path, "discover_quality", options)["actions"]
    path.write_text("class A:\n def f(self,x,*,y='secret'): return 2")
    report = invoke(tmp_path, "discover_quality", options)
    assert report["actions"][0]["item"] == "api.py#signature/A.f"
    assert "secret" not in str(report)
