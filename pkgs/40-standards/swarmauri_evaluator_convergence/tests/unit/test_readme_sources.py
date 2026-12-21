import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evaluator_convergence import ConvergenceEvaluator


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evaluator_convergence")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="ConvergenceEvaluator"
    )
    assert entry.load() is ConvergenceEvaluator


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "inspect"), ("usage", "reconcile")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    assert (
        ConvergenceEvaluator().evaluate([{"x": False}])["route"] == "discover"
    )
    assert (
        ConvergenceEvaluator().evaluate([{"x": True}])["route"] == "complete"
    )
