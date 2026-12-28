import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_knowledgegap import KnowledgeGapMeasurement


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_knowledgegap")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="KnowledgeGapMeasurement"
    )
    assert entry.load() is KnowledgeGapMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0"), ("usage", "2")]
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
        KnowledgeGapMeasurement().evaluate([{"a": True}, {"b": True}])
