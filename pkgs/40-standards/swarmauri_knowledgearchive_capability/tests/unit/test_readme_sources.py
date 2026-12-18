import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_knowledgearchive_capability import CapabilityKnowledgeArchive


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_knowledgearchive_capability")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.knowledge_archives", name="CapabilityKnowledgeArchive"
    )
    assert entry.load() is CapabilityKnowledgeArchive


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "('v2',)"), ("usage", "False")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    a = CapabilityKnowledgeArchive()
    a.record("first", {"x": True})
    a.snapshot()["first"]["x"] = False
    assert a.snapshot()["first"]["x"]
    with pytest.raises(ValueError):
        a.record("second", {"y": True})
