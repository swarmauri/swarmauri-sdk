import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_measurement_knowledgegrowth import KnowledgeGrowthMeasurement


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_measurement_knowledgegrowth")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.measurements", name="KnowledgeGrowthMeasurement"
    )
    assert entry.load() is KnowledgeGrowthMeasurement


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "1"), ("usage", "0")]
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
        KnowledgeGrowthMeasurement().evaluate([{"a": True}, {"b": True}])
