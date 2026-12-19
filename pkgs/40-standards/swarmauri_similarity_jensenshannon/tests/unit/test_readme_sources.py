import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_similarity_jensenshannon import JensenShannonSimilarity


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_similarity_jensenshannon")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.similarities", name="JensenShannonSimilarity"
    )
    assert entry.load() is JensenShannonSimilarity


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.0"), ("usage", "1.0")]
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
        JensenShannonSimilarity().similarity([1], [0, 1])
