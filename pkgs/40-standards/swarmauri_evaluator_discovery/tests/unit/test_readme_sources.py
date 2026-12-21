import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evaluator_discovery import DiscoveryEvaluator


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evaluator_discovery")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="DiscoveryEvaluator"
    )
    assert entry.load() is DiscoveryEvaluator


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "['x']"), ("usage", "[]")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    assert DiscoveryEvaluator().evaluate(
        [{"x": False, "y": True}], features={"f": ["x"]}
    )["leads"] == {"f": ["x"]}
