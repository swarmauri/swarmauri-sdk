import asyncio
import json
import subprocess
import sys

import pytest
from swarmauri_toolkit_review import ReviewToolkit
from swarmauri_toolkit_review.service import invoke, OPERATIONS
from swarmauri_toolkit_review.mcp_server import build_server


@pytest.mark.unit
def test_toolkit_cli_mcp(tmp_path):
    req = {"kind": "data", "inputs": {"data": {"a": None, "b": 1}}}
    expected = ReviewToolkit(root=tmp_path).tools["review_missingness"](
        request=req
    )
    assert expected["report"]["percentage"] == 50
    cli = subprocess.run(
        [
            sys.executable,
            "-m",
            "swarmauri_toolkit_review.cli",
            "review_missingness",
        ],
        input=json.dumps(req),
        text=True,
        capture_output=True,
        check=True,
        cwd=tmp_path,
    )
    assert json.loads(cli.stdout) == expected

    async def run():
        server = build_server(tmp_path)
        assert {t.name for t in await server.list_tools()} == set(OPERATIONS)
        _, result = await server.call_tool(
            "review_missingness", {"request": req}
        )
        assert result == expected

    asyncio.run(run())


@pytest.mark.unit
def test_review_cycle(tmp_path):
    req = {"package": ".", "sdk": False, "require_tests": False}
    (tmp_path / "pyproject.toml").write_text('[project]\nname="demo"')
    for name in ("LICENSE", "NOTICE"):
        (tmp_path / name).touch()
    before = invoke(tmp_path, "review_package", req)
    assert before["verdict"] == "blocked"
    assert json.loads(json.dumps(before)) == before
    assert "resource" not in before["context"]
    assert "logger" not in before["children"][0]["criterion"]
    rank = invoke(tmp_path, "prioritize_findings", {"reports": [before]})
    assert rank["actions"][0]["criterion"] == "file:README.md"
    (tmp_path / "README.md").touch()
    result = invoke(
        tmp_path, "verify_findings", {"before": before, "current": req}
    )
    assert result["changes"]["resolved"] == ["file:README.md"]
    assert result["current"]["verdict"] == "ready"
    with pytest.raises(ValueError, match="Stale"):
        invoke(
            tmp_path,
            "review_package",
            {**req, "revision": before["context"]["subject"]["revision"]},
        )
    with pytest.raises(ValueError, match="Incomparable"):
        invoke(
            tmp_path,
            "verify_findings",
            {"before": before, "current": {**req, "require_tests": True}},
        )


@pytest.mark.unit
def test_scope_and_claims(tmp_path):
    assert invoke(tmp_path, "review_scope", {})["packages"] == []
    assert (
        invoke(tmp_path, "review_work", {"requirements": ["build"]})["verdict"]
        == "indeterminate"
    )
    with pytest.raises(ValueError):
        invoke(
            tmp_path,
            "review_work",
            {"requirements": ["test"], "supplied": {"test": "../escape"}},
        )
    with pytest.raises(ValueError):
        invoke(
            tmp_path,
            "review_missingness",
            {"kind": "package", "inputs": {"root": "../outside"}},
        )
    with pytest.raises(ValueError):
        invoke(tmp_path, "review_scope", {"base": "--exec"})


@pytest.mark.unit
def test_trusted_report(tmp_path, monkeypatch):
    from hashlib import sha256

    pkg = tmp_path / "demo"
    pkg.mkdir()
    (pkg / "pyproject.toml").write_text('[project]\nname="demo"')
    for name in ("README.md", "NOTICE", "LICENSE"):
        (pkg / name).touch()
    req = {
        "package": "demo",
        "sdk": False,
        "require_tests": False,
        "require_readme_check": True,
        "reports": {"readme": "proof.json"},
    }

    def review():
        return invoke(tmp_path, "review_package", req)

    result = review()
    proof = json.dumps(
        {
            "validator": "readme",
            "revision": result["context"]["subject"]["revision"],
            "package": "demo",
            "command": "readme-standards check",
            "exit_code": 0,
            "status": "pass",
        }
    ).encode()
    (tmp_path / "proof.json").write_bytes(proof)
    assert review()["verdict"] == "indeterminate"
    monkeypatch.setenv(
        "SWARMAURI_REVIEW_EVIDENCE_SHA256", sha256(proof).hexdigest()
    )
    assert review()["verdict"] == "ready"
    (pkg / "README.md").write_text("changed")
    assert review()["verdict"] == "indeterminate"
