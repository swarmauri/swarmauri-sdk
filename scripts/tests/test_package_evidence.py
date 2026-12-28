"""Regression cases for trusted package validation reuse."""

import json

import pytest

from scripts import package_evidence as evidence


def workspace():
    return {
        "package": [
            {"name": "swarmauri-monorepo", "source": {"virtual": "."}},
            {
                "name": "client",
                "source": {"editable": "client"},
                "dev-dependencies": {"dev": [{"name": "util"}]},
            },
            {
                "name": "util",
                "source": {"editable": "util"},
                "optional-dependencies": {"extra": [{"name": "lib"}]},
            },
            {"name": "lib", "source": {"registry": "pypi"}, "version": "1"},
            {"name": "other", "source": {"editable": "other"}},
        ]
    }


def test_invalidation():
    lock = workspace()
    tree = b"1\tpkgs/client/test.py\0a\tpkgs/util/x.py\0b\tpkgs/other/y.py\0"
    keys = evidence.fingerprints(lock, tree, "base")
    changed = evidence.fingerprints(lock, tree.replace(b"a\t", b"z\t"), "base")
    assert {x for x in keys if keys[x] != changed[x]} == {"client", "util"}
    assert all(
        k != evidence.fingerprints(lock, tree + b"c\tindex.toml\0", "base")[x]
        for x, k in keys.items()
    )
    assert all(
        k != evidence.fingerprints(lock, tree, "new")[x] for x, k in keys.items()
    )
    lock["package"][3]["version"] = "2"
    new = evidence.fingerprints(lock, tree, "base")
    assert {x for x in keys if keys[x] != new[x]} == {"client", "util"}


@pytest.mark.parametrize(
    "case",
    [
        "match",
        "failure",
        "cancelled",
        "skipped",
        "foreign",
        "fork",
        "base",
        "unavailable",
        "untrusted",
        "stale",
    ],
)
def test_only_confirmed_success(case, monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/sdk")
    monkeypatch.setenv("REUSE_TESTS", "false" if case == "untrusted" else "true")
    monkeypatch.setenv("GITHUB_EVENT_PATH", "event.json")
    pr = {
        "number": 42,
        "head": {
            "ref": "feature",
            "repo": {"full_name": "fork/sdk" if case == "fork" else "owner/sdk"},
        },
        "base": {"sha": "abc"},
    }
    (tmp_path / "event.json").write_text(json.dumps({"pull_request": pr}))
    (tmp_path / "pkgs").mkdir()
    (tmp_path / "pkgs/uv.lock").touch()
    monkeypatch.setattr(evidence.tomllib, "load", lambda _: workspace())
    monkeypatch.setattr(evidence.subprocess, "check_output", lambda _: b"")
    key = (
        evidence.fingerprints(workspace(), b"", "abc")["client"]
        if case != "stale"
        else "old"
    )

    def api(endpoint):
        assert case not in {"fork", "untrusted"}
        if case == "unavailable":
            raise OSError
        if "workflows" in endpoint:
            title = f"Validate PR #{43 if case == 'foreign' else 42} on {'def' if case == 'base' else 'abc'}"
            return {
                "workflow_runs": [
                    {
                        "display_title": title,
                        "head_repository": {"full_name": "owner/sdk"},
                        "id": 12,
                    }
                ]
            }
        return {
            "jobs": [
                {
                    "name": f"branch-checks / run-tests (client, {key})",
                    "html_url": "link",
                    "conclusion": case
                    if case in ("failure", "cancelled")
                    else "success",
                    "steps": [
                        {
                            "name": "Run Pytests",
                            "conclusion": "skipped" if case == "skipped" else "success",
                        }
                    ],
                }
            ]
        }

    monkeypatch.setattr(evidence, "api", api)
    entries = [{"package_path": path, "tests": ""} for path in ["client", "other"]]
    result = evidence.filter_matrix(entries)
    assert [entry["package_path"] for entry in result] == (
        ["other"] if case == "match" else ["client", "other"]
    )
