import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_model_vocabulary import VocabularyModel


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_model_vocabulary")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.models", name="VocabularyModel"
    )
    assert entry.load() is VocabularyModel


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected",
    [("quick_start", "((1.0, 2.0),)"), ("usage", "((0.0, 0.0),)")],
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_core.models.IEmbeddingModel import EmbeddingRequest

    model = VocabularyModel(vocabulary=("a", "b"))
    assert model.embed(EmbeddingRequest(("a", "b"))).vectors == (
        (1.0, 0.0),
        (0.0, 1.0),
    )
    with pytest.raises(ValueError):
        VocabularyModel(vocabulary=("a", "a"))
