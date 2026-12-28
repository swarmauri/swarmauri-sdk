import importlib.util
import json
from pathlib import Path
import subprocess

import pytest

spec = importlib.util.spec_from_file_location(
    "publishing", Path(__file__).parents[1] / "pypi_environment.py"
)
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)


@pytest.mark.parametrize("layer", sorted(policy.ARCHIVED | {policy.PENDING}))
def test_retired_packages_never_enter_batches(tmp_path, monkeypatch, layer):
    monkeypatch.chdir(tmp_path)
    member = f"{layer}/example"
    manifest = Path("pkgs") / member / "pyproject.toml"
    manifest.parent.mkdir(parents=True)
    manifest.write_text('[project]\nname = "example"\n')
    assert policy.routine_release("40-standards/example")
    assert not policy.routine_release(member)
    with pytest.raises(ValueError):
        policy.package_name(member, batch=True)
    with pytest.raises(ValueError):
        policy.package_name(member)
    with manifest.open("a") as stream:
        stream.write('classifiers = ["Development Status :: 7 - Inactive"]\n')
    if layer in policy.ARCHIVED:
        with pytest.raises(ValueError):
            policy.package_name(member)
    else:
        assert policy.package_name(member) == "example"
        monkeypatch.setenv("MEMBER", member)
        monkeypatch.setenv("PROJECT_SCOPED", "false")
        monkeypatch.setenv("PUBLISH_MODE", "auto")
        monkeypatch.setattr(policy, "is_new", lambda name: True)
        with pytest.raises(ValueError, match="existing PyPI project"):
            policy.main()


def test_scoped_target():
    assert policy.target_for("Foo._-Bar", True, "trusted") == "pypi-foo-bar"
    assert policy.target_for("Foo", False, "auto") == policy.SHARED
    with pytest.raises(ValueError):
        policy.target_for("Foo", True, "token")
    for reserved in ("trusted_publishing", "new.package.approval"):
        with pytest.raises(ValueError):
            policy.target_for(reserved, True, "trusted")


@pytest.mark.parametrize("member", ["../bad", "/tmp/bad", "a/b\nx=y", "a/../b", "a/b;"])
def test_rejects_invalid_member(member):
    with pytest.raises(ValueError):
        policy.package_name(member)


@pytest.mark.parametrize(
    "new,protected,expected",
    [
        (True, True, True),
        (True, False, True),
        (False, True, False),
        (False, False, True),
    ],
)
def test_gate_selection(monkeypatch, new, protected, expected):
    monkeypatch.setattr(
        policy, "has_reviewers", lambda name: name == policy.GATE or protected
    )
    assert policy.needs_gate("pypi-test", new) is expected


def test_missing_target_stops_even_first_release(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "org/repo")

    def missing(*args, **kwargs):
        raise subprocess.CalledProcessError(1, "gh")

    monkeypatch.setattr(subprocess, "check_output", missing)
    with pytest.raises(subprocess.CalledProcessError):
        policy.needs_gate("pypi-missing", True)


def test_empty_reviewer_list_does_not_protect(monkeypatch):
    monkeypatch.setenv("GITHUB_REPOSITORY", "org/repo")

    def response(args, **kwargs):
        return json.dumps(
            {
                "name": args[-1].split("/")[-1],
                "protection_rules": [
                    {"type": "wait_timer"},
                    {"type": "required_reviewers", "reviewers": []},
                ],
            }
        )

    monkeypatch.setattr(subprocess, "check_output", response)
    with pytest.raises(RuntimeError, match="requires reviewers"):
        policy.needs_gate(policy.SHARED, False)


def test_gate_does_not_change_auto_authentication(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    member = Path("pkgs/layer/example")
    member.mkdir(parents=True)
    (member / "pyproject.toml").write_text('[project]\nname = "Example"')
    output = tmp_path / "output"
    monkeypatch.setenv("MEMBER", "layer/example")
    monkeypatch.setenv("PROJECT_SCOPED", "false")
    monkeypatch.setenv("PUBLISH_MODE", "auto")
    monkeypatch.setenv("GITHUB_OUTPUT", str(output))
    monkeypatch.setattr(policy, "is_new", lambda name: False)
    monkeypatch.setattr(policy, "has_reviewers", lambda name: name == policy.GATE)
    policy.main()
    assert output.read_text().splitlines() == [
        "package_name=Example",
        "publish_environment=pypi-trusted-publishing",
        "requires_approval=true",
        "new_package=false",
    ]


@pytest.mark.parametrize(
    "status,expected", [(200, False), (404, True), (403, None), (500, None)]
)
def test_pypi_errors_do_not_skip_approval(monkeypatch, status, expected):
    from unittest.mock import MagicMock

    def fetch(url, timeout):
        if status != 200:
            raise policy.HTTPError(url, status, "error", {}, None)
        response = MagicMock()
        response.__enter__.return_value.status = status
        return response

    monkeypatch.setattr(policy, "urlopen", fetch)
    if expected is None:
        with pytest.raises(policy.HTTPError):
            policy.is_new("example")
    else:
        assert policy.is_new("example") is expected


def test_archived_layers_exclude_pending_migrations():
    assert policy.ARCHIVED == {"990_deprecated_unpublished", "999_deprecated_dead"}
    assert "997_deprecated_pending_migration" not in policy.ARCHIVED
