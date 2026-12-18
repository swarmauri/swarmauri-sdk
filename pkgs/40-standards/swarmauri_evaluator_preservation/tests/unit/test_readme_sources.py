import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evaluator_preservation import PreservationEvaluator


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evaluator_preservation")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="PreservationEvaluator"
    )
    assert entry.load() is PreservationEvaluator


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "True"), ("usage", "False")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    assert not PreservationEvaluator().evaluate(
        [{"x": True, "y": False}, {"x": True, "y": True}],
        verified_before=["x"],
    )["accepted"]
