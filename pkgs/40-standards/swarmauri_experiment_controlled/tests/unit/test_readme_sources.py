import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_experiment_controlled import ControlledExperiment


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_experiment_controlled")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.experiments", name="ControlledExperiment"
    )
    assert entry.load() is ControlledExperiment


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

    with pytest.raises(ValueError):
        ControlledExperiment().run(
            ExperimentPlan(
                ("a", "b"), evaluate, conditions=lambda k: {"runtime": k}
            )
        )
    settings = {"revision": "1"}

    def mutate(k):
        settings["revision"] = "2"
        return evaluate(k)

    with pytest.raises(ValueError):
        ControlledExperiment().run(
            ExperimentPlan(("a", "b"), mutate, conditions=lambda k: settings)
        )
