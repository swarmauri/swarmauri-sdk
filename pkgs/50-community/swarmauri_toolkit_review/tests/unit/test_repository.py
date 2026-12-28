"""Use the toolkit against non-SDK repositories."""

import pytest
from swarmauri_toolkit_review.service import invoke


def review(root, **request):
    return invoke(root, "review_repository", request)


@pytest.mark.unit
def test_docs_only_and_repair(tmp_path):
    assert review(tmp_path)["status"] == "inventory"
    assert not review(tmp_path)["findings"]
    assert review(tmp_path, required=["guide.md"])["status"] == "blocked"
    (tmp_path / "guide.md").write_text("Instructions")
    assert review(tmp_path, required=["guide.md"])["status"] == "checked"


@pytest.mark.unit
def test_pnpm_scope_and_missing_script(tmp_path):
    app = tmp_path / "app"
    app.mkdir()
    (app / "package.json").write_text(
        '{"packageManager":"pnpm@10","scripts":{"build":"private-command"}}'
    )
    r = review(tmp_path, directory="app", scripts=["test", "build"])
    assert r["profiles"] == ["node", "pnpm"]
    assert r["findings"][0]["keys"] == ["scripts", "test"]
    assert len(r["findings"]) == 1
    assert "private-command" not in str(r)
    assert review(app, scripts=["build"])["status"] == "checked"


@pytest.mark.unit
def test_registry_and_index_requirements(tmp_path):
    (tmp_path / ".ssot").mkdir()
    (tmp_path / ".ssot/registry.json").write_text('{"features":["abc"]}')
    (tmp_path / "index.toml").write_text('schema_version="1"')
    fields = [
        {"file": ".ssot/registry.json", "keys": ["features"]},
        {"file": "index.toml", "keys": ["schema_version"]},
    ]
    assert review(tmp_path, fields=fields)["status"] == "checked"
    (tmp_path / ".ssot/registry.json").write_text('{"features":[]}')
    assert review(tmp_path, fields=fields)["status"] == "blocked"


@pytest.mark.unit
def test_malformed_and_untrusted(tmp_path):
    (tmp_path / "package.json").write_text('{"a":1,"a":2}')
    assert review(tmp_path)["status"] == "inspect"
    assert review(tmp_path, required=["../secret"])["status"] == "inspect"
    with pytest.raises(ValueError):
        review(tmp_path, directory="..")
    with pytest.raises(ValueError):
        review(
            tmp_path, fields=[{"file": "pnpm-lock.yaml", "keys": ["packages"]}]
        )
