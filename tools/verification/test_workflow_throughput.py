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
