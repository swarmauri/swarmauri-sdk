import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_model_replay import ReplayModel


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_model_replay")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.models", name="ReplayModel"
    )
    assert entry.load() is ReplayModel


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "ok"), ("usage", "3")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_core.models.ITextGenerationModel import GenerationRequest

    model = ReplayModel(records={"abc": "ok"})
    with pytest.raises(ValueError):
        model.generate(GenerationRequest("abc", input_limit=1))
    with pytest.raises(ValueError):
        GenerationRequest("abc", max_tokens=False)
