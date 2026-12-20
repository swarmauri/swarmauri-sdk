"""Guard PR concurrency and the default batch publishing path."""

from pathlib import Path

import yaml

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
