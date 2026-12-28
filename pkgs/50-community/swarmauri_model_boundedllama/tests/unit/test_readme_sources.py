import tomllib
import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_model_boundedllama import BoundedLlamaModel


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_model_boundedllama")
    manifest = Path(__file__).resolve().parents[2] / "pyproject.toml"
    with manifest.open("rb") as stream:
        assert dist.version == tomllib.load(stream)["project"]["version"]
    (entry,) = dist.entry_points.select(
        group="swarmauri.models", name="BoundedLlamaModel"
    )
    assert entry.load() is BoundedLlamaModel


@pytest.mark.unit
@pytest.mark.parametrize("script", ["quick_start", "usage"])
def test_examples(script, capsys, monkeypatch):
    monkeypatch.setattr("sys.argv", [script])
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert (
        capsys.readouterr().out.strip() == "Pass a local checkpoint directory"
    )


@pytest.mark.unit
def test_wrong_family(tmp_path):
    (tmp_path / "config.json").write_text('{"model_type":"unknown"}')
    with pytest.raises(ValueError, match="Expected a llama"):
        BoundedLlamaModel(checkpoint=tmp_path)
