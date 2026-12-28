"""Guard PR concurrency and the default batch publishing path."""

import subprocess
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


def test_all_sdk_jobs_run_on_github_hosted_ubuntu():
    for path in WORKFLOWS.glob("*.y*ml"):
        for name, job in workflow(path.name)["jobs"].items():
            if "uses" not in job:
                assert job["runs-on"] == "ubuntu-latest", (path.name, name)


def test_package_matrices_preserve_test_isolation():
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
        assert job["runs-on"] == "ubuntu-latest"
        assert job["env"]["PYTHON_VERSIONS"] == "3.11 3.12 3.13 3.14 3.15"
        assert job["env"]["UV_LOCKED"] == "true"
        assert job["env"]["UV_LINK_MODE"] == "hardlink"
        setup = next(s for s in job["steps"] if "setup-uv@" in s.get("uses", ""))
        assert setup["with"]["enable-cache"] == "false"
        assert setup["with"]["cache-local-path"] == "${{ runner.temp }}/package-uv"
        tests = next(s for s in job["steps"] if s.get("name") == "Run Pytests")
        run = tests["run"]
        assert job["env"]["UV_CONCURRENT_BUILDS"] == "2"
        assert job["env"]["UV_CONCURRENT_INSTALLS"] == "2"
        assert job["env"]["PYTHON_VERSIONS"].split() == [
            "3.11",
            "3.12",
            "3.13",
            "3.14",
            "3.15",
        ]
        assert 'read -r -a versions <<< "$PYTHON_VERSIONS"' in run
        assert 'for version in "${versions[@]}"' in run
        assert "set -o pipefail" in run
        assert "|| status=$?" in run
        assert (
            'uv run --isolated --directory "$PKG_PATH" --package "$PACKAGE_NAME" '
            '--python "$version" -- python -m pytest -vvv'
        ) in run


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


def test_ordered_dispatch_advances_once_and_stops_after_last_batch():
    dispatcher = workflow("v0.10.0_mono_prepare_validate_publish.yaml")["jobs"]
    batch = workflow("v0.10.0_mono_prepare_validate_publish_batch.yaml")["jobs"]
    for job in (dispatcher["dispatch-batches"], batch["dispatch-next"]):
        assert job["uses"] == "./.github/workflows/dispatch-next-batch.yml"
    assert batch["dispatch-next"]["needs"] == "release"
    assert "needs.release.result == 'success'" in batch["dispatch-next"]["if"]
    assert "inputs.remaining_plan != ''" in batch["dispatch-next"]["if"]
    code = workflow("dispatch-next-batch.yml")["jobs"]["dispatch"]["steps"][0]["with"][
        "script"
    ]
    assert "setTimeout" not in code
    harness = (
        """
    const assert = require("node:assert/strict");
    const calls = [];
    const context = {repo:{owner:"org",repo:"repo"},ref:"refs/heads/master"};
    const github = {rest:{actions:{createWorkflowDispatch: async data=>calls.push(data)}}};
    const core = {summary:{addRaw:()=>({write:async()=>{}})}};
    async function dispatch() {
    """
        + code
        + """
    }
    (async()=>{
      process.env.PLAN = JSON.stringify({include:[1,2,3].map(index=>({
        index, label:"batch"+index, members:["layer/pkg"+index]
      }))});
      process.env.BUMP_TYPE="patch";
      process.env.PUBLISH_MODE="trusted";
      process.env.CADENCE="0";
      for (let i=1;i<=3;i++) {
        await dispatch();
        assert.equal(calls.length, i);
        const {inputs,ref} = calls.at(-1);
        assert.equal(ref,context.ref);
        assert.equal(inputs.batch_index,String(i));
        assert.deepEqual(JSON.parse(inputs.members_json),["layer/pkg"+i]);
        assert.equal(inputs.publish_mode,"trusted");
        assert.equal(inputs.cadence_seconds,"0");
        process.env.PLAN=inputs.remaining_plan;
      }
      assert.equal(process.env.PLAN,"");
      process.env.PLAN='{"include":[]}';
      await assert.rejects(dispatch);
      assert.equal(calls.length,3);
    })().catch(error=>{console.error(error);process.exitCode=1});
    """
    )
    subprocess.run(["node", "-"], input=harness, text=True, check=True, timeout=10)


def test_release_builds_do_not_publish_and_gates_are_required():
    batch = workflow("v0.10.0_mono_prepare_validate_publish_batch.yaml")
    assert "concurrency" not in batch
    jobs = batch["jobs"]
    build, release = jobs["build"], jobs["release"]
    assert "max-parallel" not in build["strategy"]
    assert build["permissions"] == {"contents": "read"}
    assert "environment" not in build
    assert "build" in release["needs"]
    assert "needs.build.result == 'success'" in release["if"]
    assert release["strategy"]["max-parallel"] == "1"
    assert release["concurrency"]["queue"] == "max"
    assert jobs["commit"]["concurrency"]["queue"] == "max"
    upload = next(
        step
        for step in build["steps"]
        if step.get("uses") == "actions/upload-artifact@v4"
    )
    download = next(
        step
        for step in release["steps"]
        if step.get("uses") == "actions/download-artifact@v4"
    )
    assert upload["with"]["name"] == download["with"]["name"]
    assert "needs.commit.outputs.checkout_ref" in upload["with"]["name"]
    single = workflow("v0.10.0_single_prepare_validate_publish.yaml")["jobs"]
    for flow in (jobs, single):
        assert "needs.pypi_approval_gate.result == 'success'" in flow["release"]["if"]
        assert (
            flow["pypi_approval_gate"]["environment"]["name"]
            == "pypi-new-package-approval"
        )
        assert any(
            "Verify PyPI" in step.get("name", "") for step in flow["release"]["steps"]
        )
    assert "needs.test.outputs.changed == 'true'" in single["commit"]["if"]
    assert (
        "needs.test.outputs.changed == 'false' && needs.commit.result == 'skipped'"
        in single["release"]["if"]
    )
    assert "needs.test.result == 'success'" in single["release"]["if"]


def test_matching_evidence_stops_before_older_pages(monkeypatch):
    from scripts import package_evidence

    monkeypatch.setenv("GITHUB_REPOSITORY", "owner/sdk")
    pr = {"number": 1, "base": {"sha": "base"}, "head": {"ref": "topic"}}

    def api(endpoint):
        if "workflows/" in endpoint:
            return {
                "workflow_runs": [
                    {
                        "id": 1,
                        "display_title": "Validate PR #1 on base",
                        "head_repository": {"full_name": "owner/sdk"},
                    }
                ]
            }
        assert endpoint.endswith("&page=1")
        return {
            "jobs": [
                {
                    "name": "matched",
                    "html_url": "link",
                    "conclusion": "success",
                    "steps": [{"name": "Run Pytests", "conclusion": "success"}],
                }
            ]
            * 100
        }

    monkeypatch.setattr(package_evidence, "api", api)
    assert list(package_evidence.successful_jobs(pr, {"matched"})) == [
        ("matched", "link")
    ]


def test_build_only_cannot_write_or_publish():
    batch = workflow("v0.10.0_mono_prepare_validate_publish_batch.yaml")
    jobs = batch["jobs"]
    for job in ("commit", "release"):
        assert "!inputs.build_only" in jobs[job]["if"]
    assert "needs.test.result == 'success'" in jobs["build"]["if"]
    assert "needs.commit.result == 'skipped'" in jobs["build"]["if"]
    assert "needs.pypi_approval_gate.result == 'success'" in jobs["build"]["if"]
    assert "needs.release.result == 'success'" in jobs["dispatch-next"]["if"]


def test_native_matrix_keeps_runner_policy_and_locked_tests():
    jobs = workflow("v0.10.0_validate_changed_files.yaml")["jobs"]
    base = jobs["run-tests"]
    native = jobs["native-tests"]
    seed = jobs["native-wheels"]
    assert native["env"] == base["env"]
    assert native["runs-on"] == base["runs-on"]
    assert native["steps"][:4] + native["steps"][-3:] == base["steps"]
    cache, python, tests = base["steps"][-3:]
    assert cache["uses"] == "actions/cache@v4"
    assert "github.ref == 'refs/heads/master'" in cache["if"]
    assert "github.event_name == 'workflow_dispatch'" in cache["if"]
    assert "runner.environment == 'github-hosted'" in cache["if"]
    assert "hashFiles('pkgs/uv.lock')" in cache["with"]["key"]
    assert cache["with"]["key"].startswith("sdk-hosted-master-native-")
    assert "restore-keys" not in cache["with"]
    assert "PYTHON_VERSIONS" in python["run"]
    assert "SDK_FULL_REGISTRY=0" in tests["run"]
    benchmark = jobs["registry-benchmark"]
    assert benchmark["runs-on"] == base["runs-on"]
    assert benchmark["env"] == base["env"]
    assert benchmark["steps"][-1]["env"]["SDK_FULL_REGISTRY"] == "1"
    assert "for version in $PYTHON_VERSIONS" in benchmark["steps"][-1]["run"]
    assert native["strategy"]["fail-fast"] == "false"
    for job in (native, seed):
        assert "outputs.native != '[]'" in job["if"]
        assert "inputs.verify_runner" in job["if"]
        assert job["runs-on"] == "ubuntu-latest"
    assert "native-wheels" not in base["needs"]
    assert "native-wheels" in native["needs"]
    compiled = seed["steps"][-3]
    assert compiled["uses"] == "actions/cache@v4"
    assert "github.ref == 'refs/heads/master'" in compiled["if"]
    assert "github.event_name == 'workflow_dispatch'" in compiled["if"]
    assert "runner.environment == 'github-hosted'" in compiled["if"]
    assert compiled["with"]["path"].endswith("/git/*/*/gensim-*.whl")
    assert "hashFiles('pkgs/uv.lock')" in compiled["with"]["key"]
    assert compiled["with"]["key"].startswith("sdk-hosted-master-gensim-")
    assert "restore-keys" not in compiled["with"]
    assert "--locked" in seed["steps"][-2]["run"]
    assert "--no-install-workspace" in seed["steps"][-2]["run"]
    assert "outputs.native" in jobs["detect-changed-files"]["steps"][-1]["if"]
