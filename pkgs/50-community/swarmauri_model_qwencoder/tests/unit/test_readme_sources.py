import tomllib
import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_model_qwencoder import QwenCoderModel


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_model_qwencoder")
    manifest = Path(__file__).resolve().parents[2] / "pyproject.toml"
    with manifest.open("rb") as stream:
        assert dist.version == tomllib.load(stream)["project"]["version"]
    (entry,) = dist.entry_points.select(
        group="swarmauri.models", name="QwenCoderModel"
    )
    assert entry.load() is QwenCoderModel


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
    with pytest.raises(ValueError, match="Expected a qwen2"):
        QwenCoderModel(checkpoint=tmp_path)


@pytest.mark.unit
def test_reject_unpinned_checkpoint(tmp_path):
    (tmp_path / "config.json").write_text('{"model_type":"qwen2"}')
    with pytest.raises(ValueError, match="Unexpected Qwen"):
        QwenCoderModel(checkpoint=tmp_path)
