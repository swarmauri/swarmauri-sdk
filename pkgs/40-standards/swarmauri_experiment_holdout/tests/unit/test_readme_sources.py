import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_experiment_holdout import HoldoutExperiment


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_experiment_holdout")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.experiments", name="HoldoutExperiment"
    )
    assert entry.load() is HoldoutExperiment


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "b"), ("usage", "False")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_experimentrecords_default import ExperimentPlan

    def evaluate(key):
        return {"api": True, "test": key == "b"}

    calls = []

    def validate(key):
        calls.append(key)
        return {"novel": False}

    result = HoldoutExperiment().run(
        ExperimentPlan(("a", "b"), evaluate, holdout=validate)
    )
    assert (
        calls == ["b"]
        and result.selected == "b"
        and not result.validation["novel"]
    )
    with pytest.raises(ValueError):
        HoldoutExperiment().run(
            ExperimentPlan(("a", "b"), evaluate, holdout=evaluate)
        )
    with pytest.raises(ValueError):
        HoldoutExperiment().run(ExperimentPlan(("a", "b"), evaluate))
