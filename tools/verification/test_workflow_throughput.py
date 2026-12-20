"""Guard PR concurrency and the default batch publishing path."""

from pathlib import Path

import yaml

from scripts import package_ci
from scripts.verify_package_metadata import collect_rows, failures

WORKFLOWS = Path(__file__).resolve().parents[2] / ".github" / "workflows"


def workflow(name):
    return yaml.load(
        (WORKFLOWS / name).read_text(encoding="utf-8"), Loader=yaml.BaseLoader
    )


def test_validation_is_scoped_to_the_pr_and_reruns_are_isolated():
    concurrency = workflow("pr-change-validation.yml")["concurrency"]
    assert "github.event.pull_request.number" in concurrency["group"]
    assert "github.run_id" in concurrency["group"]
    assert "github.run_attempt == 1" in concurrency["cancel-in-progress"]


def test_batch_publication_delay_is_opt_in():
    batch = workflow("v0.10.0_mono_prepare_validate_publish_batch.yaml")
    inputs = batch["on"]["workflow_dispatch"]["inputs"]
    assert inputs["cadence_seconds"]["default"] == "0"
    for step in batch["jobs"]["release"]["steps"]:
        if any(
            line.strip().startswith("sleep ")
            for line in step.get("run", "").splitlines()
        ):
            assert "inputs.cadence_seconds != '0'" in step.get("if", "")


def test_only_package_jobs_use_trusted_capacity():
    validation = workflow("v0.10.0_validate_changed_files.yaml")["jobs"]
    assert validation["detect-changed-files"]["runs-on"] == "ubuntu-latest"
    for name in (
        "pr-runner-policy.yml",
        "readme-standards.yml",
        "v0.10.0_license-scan.yml",
        "v0.10.0_package-metadata.yaml",
    ):
        assert all(
            job["runs-on"] == "ubuntu-latest" for job in workflow(name)["jobs"].values()
        )
    matrices = [job for key, job in validation.items() if key.startswith("run-tests")]
    from scripts.package_ci import MATRICES

    assert len(matrices) == len(MATRICES)
    for job, key in zip(matrices, MATRICES):
        assert f"outputs.{key})" in job["strategy"]["matrix"]["package_tests"]
        assert "max-parallel" not in job["strategy"]
        assert "needs.runner-policy.outputs.trusted" in job["runs-on"]
        assert job["env"]["PYTHON_VERSIONS"] == "3.11 3.12 3.13 3.14 3.15"
        assert job["env"]["UV_LOCKED"] == "true"


def test_manual_validation_only_accepts_active_catalog_members():
    import pytest

    from scripts.package_ci import member_changes

    packages = [{"layer": "40-standards", "path": "pkgs/40-standards/example"}]
    assert (
        member_changes(packages, ["40-standards/example"])
        == b"pkgs/40-standards/example/pyproject.toml\0"
    )
    for invalid in ([], ["../example"], ["unknown"], "example", [None]):
        with pytest.raises(ValueError):
            member_changes(packages, invalid)


def test_one_policy_and_one_lint_batch_gate_the_required_check():
    caller = workflow("pr-change-validation.yml")["jobs"]
    assert [
        name for name, job in caller.items() if "verify_runner" in job.get("with", {})
    ] == ["branch-checks"]
    assert caller["branch-checks"]["uses"].endswith(
        "/v0.10.0_validate_changed_files.yaml@master"
    )
    gate = caller["detect-changed-files"]
    assert "always()" in gate["if"]
    assert gate["steps"][0]["env"]["RESULT"] == "${{ needs.branch-checks.result }}"
    jobs = workflow("v0.10.0_validate_changed_files.yaml")["jobs"]
    assert jobs["runner-policy"]["uses"] == "./.github/workflows/pr-runner-policy.yml"
    steps = jobs["detect-changed-files"]["steps"]
    (lint,) = [s for s in steps if s.get("uses") == "./.github/actions/lint-members"]
    assert lint["with"]["members"] == "${{ steps.detect.outputs.lint_members }}"
    for name, job in jobs.items():
        if name.startswith("run-tests"):
            assert "ruff" not in str(job["steps"]).lower()
            assert "lint-members" not in str(job["steps"])
            assert "needs.detect-changed-files.result == 'success'" in job["if"]


def test_lint_includes_packages_with_reusable_test_evidence(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GITHUB_OUTPUT", "output")
    monkeypatch.setattr(package_ci, "filter_matrix", lambda entries: [])
    Path("index.toml").write_text(
        'packages = [{path="pkgs/40-standards/a", layer="40-standards"}]'
    )
    Path("changed_files.bin").write_bytes(b"pkgs/40-standards/a/code.py\0")
    package_ci.main()
    outputs = dict(
        line.split("=", 1) for line in Path("output").read_text().splitlines()
    )
    assert outputs["lint_members"] == '["40-standards/a"]'
    assert outputs["matrix"] == outputs["overflow_matrix"] == "[]"


def test_metadata_delegates_only_migrated_readmes(tmp_path):
    package = tmp_path / "pkgs" / "example"
    package.mkdir(parents=True)
    (package / "pyproject.toml").write_text('[project]\nname = "example"')
    readme = package / "README.md"
    readme.write_text("legacy README without badges")
    assert ("pkgs/example", "readme") in failures(collect_rows(tmp_path))
    readme.write_text("<!-- readme-standards:begin branding -->")
    rows = collect_rows(tmp_path)
    assert rows[0]["readme"] is None
    assert ("pkgs/example", "readme") not in failures(rows)
    assert ("pkgs/example", "license_file") in failures(rows)
