import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_knowledgearchive_negative import NegativeKnowledgeArchive


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_knowledgearchive_negative")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.knowledge_archives", name="NegativeKnowledgeArchive"
    )
    assert entry.load() is NegativeKnowledgeArchive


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
    with pytest.raises(ValueError):
        NegativeKnowledgeArchive(scope="v").record("x", "")
