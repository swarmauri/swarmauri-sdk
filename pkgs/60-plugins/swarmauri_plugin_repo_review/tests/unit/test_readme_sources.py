import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_plugin_repo_review import RepoReviewPlugin


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_plugin_repo_review")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.plugins", name="RepoReviewPlugin"
    )
    assert entry.load() is RepoReviewPlugin


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "7"), ("usage", "0.1.0")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from tempfile import TemporaryDirectory
    import json

    with TemporaryDirectory() as root:
        p = RepoReviewPlugin()
        assert p.validate()["skills"] == p.skills()
        with pytest.raises(KeyError):
            p.skill("../x")
        out = p.marketplace(Path(root) / "local")
        assert (
            json.loads((out / ".agents/plugins/marketplace.json").read_text())[
                "plugins"
            ][0]["source"]["path"]
            == "./repo-review"
        )
        assert (out / "repo-review/.mcp.json").is_file()
        with pytest.raises(FileExistsError):
            p.export(out)
