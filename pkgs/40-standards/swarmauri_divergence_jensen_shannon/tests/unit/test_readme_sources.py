import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_divergence_jensen_shannon import JensenShannonDivergence


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_divergence_jensen_shannon")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.divergences", name="JensenShannonDivergence"
    )
    assert entry.load() is JensenShannonDivergence


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "0.6931"), ("usage", "0.0")]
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
        JensenShannonDivergence().evaluate([1], [1, 0])
