import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_searchstrategy_negativeknowledge import (
    NegativeKnowledgeSearchStrategy,
)


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_searchstrategy_negativeknowledge")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.search_strategies",
        name="NegativeKnowledgeSearchStrategy",
    )
    assert entry.load() is NegativeKnowledgeSearchStrategy


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "[2]"), ("usage", "[1, 2]")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_knowledgearchive_negative import NegativeKnowledgeArchive

    a = NegativeKnowledgeArchive(scope="x")
    assert (
        list(
            NegativeKnowledgeSearchStrategy().propose([], archive=a, scope="x")
        )
        == []
    )
