import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_searchstrategy_modelguided import ModelGuidedSearchStrategy


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_searchstrategy_modelguided")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.search_strategies", name="ModelGuidedSearchStrategy"
    )
    assert entry.load() is ModelGuidedSearchStrategy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "[2]"), ("usage", "[2]")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    calls = []
    assert not list(
        ModelGuidedSearchStrategy(limit=1).propose(
            "x", generate=lambda t: calls.append(t) or [0, 1], allowed=bool
        )
    )
    assert calls == ["x"]
