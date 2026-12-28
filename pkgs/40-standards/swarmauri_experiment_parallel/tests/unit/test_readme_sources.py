import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_experiment_parallel import ParallelExperiment


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_experiment_parallel")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.experiments", name="ParallelExperiment"
    )
    assert entry.load() is ParallelExperiment


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "B"), ("usage", "1")]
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

    plan = ExperimentPlan(
        ("A", "B"), lambda c: {"api": True, "test": c == "B"}, lambda rows: "C"
    )
    experiment = ParallelExperiment()
    assert experiment.run(plan).selected == "B"
    with pytest.raises(ValueError):
        experiment.select({"a": {"x": True}, "b": {"y": False}})
    assert (
        experiment.select(
            {
                "a": {"x": True, "y": False, "z": False},
                "b": {"x": False, "y": True, "z": True},
            }
        ).selected
        == "a"
    )
