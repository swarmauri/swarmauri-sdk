import tomllib
import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_model_transformers import TransformersModel


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_model_transformers")
    manifest = Path(__file__).resolve().parents[2] / "pyproject.toml"
    with manifest.open("rb") as stream:
        assert dist.version == tomllib.load(stream)["project"]["version"]
    (entry,) = dist.entry_points.select(
        group="swarmauri.models", name="TransformersModel"
    )
    assert entry.load() is TransformersModel


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "offline"), ("usage", "3")]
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

    # A lightweight test double avoids model downloads.
    class ExampleEngine:
        def encode(self, packet):
            return tuple(packet)

        def complete(self, ids, *, max_tokens):
            return ("offline", len(ids), 1)

    model = TransformersModel(engine=ExampleEngine())
    with pytest.raises(ValueError):
        model.generate(GenerationRequest("abc", input_limit=1))
    with pytest.raises(ValueError):
        GenerationRequest("abc", max_tokens=False)
