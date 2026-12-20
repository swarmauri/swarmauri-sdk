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


def test_pr_runner_policy_and_required_check():
    caller = workflow("pr-change-validation.yml")["jobs"]
    validation = workflow("v0.10.0_validate_changed_files.yaml")
    jobs = validation["jobs"]
    assert caller["branch-checks"]["uses"].endswith(
        "/v0.10.0_validate_changed_files.yaml@master"
    )
    assert [
        name for name, job in caller.items() if "verify_runner" in job.get("with", {})
    ] == ["branch-checks"]
    assert jobs["runner-policy"]["uses"] == "./.github/workflows/pr-runner-policy.yml"
    assert set(validation["on"]["workflow_call"]["inputs"]) == {
        "scope",
        "verify_runner",
    }
    for name in (
        "license-scan",
        "readme-standards",
        "tls-readme-workflow",
        "verify",
        "detect-changed-files",
        "run-tests",
        "run-tests-overflow",
    ):
        runner = jobs[name]["runs-on"]
        assert "needs.runner-policy.outputs.trusted == 'true'" in runner
        assert "|| 'ubuntu-latest'" in runner
    assert jobs["lint"]["runs-on"] == "ubuntu-latest"
    result = validation["on"]["workflow_call"]["outputs"]["package_result"]["value"]
    for name in ("detect-changed-files", "lint", "run-tests", "run-tests-overflow"):
        assert f"jobs.{name}.result == 'success'" in result
    gate = caller["detect-changed-files"]
    assert "always()" in gate["if"]
    assert (
        "needs.branch-checks.outputs.package_result"
        in gate["steps"][0]["env"]["RESULT"]
    )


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
