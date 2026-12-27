from importlib.metadata import distribution
from pathlib import Path
from runpy import run_path
import pytest
from swarmauri_tool_inspectcontent import InspectContentTool, __version__


@pytest.mark.example
@pytest.mark.parametrize("source", ["quick_start", "usage"])
def test_readme(source):
    dist = distribution("swarmauri_tool_inspectcontent")
    assert dist.version == __version__
    assert any(
        ep.group == "swarmauri.tools" and ep.load() is InspectContentTool
        for ep in dist.entry_points
    )
    ns = run_path(
        str(
            Path(__file__).resolve().parents[2]
            / "docs"
            / "readme"
            / (source + ".py")
        )
    )

    if source == "usage":
        tool = ns["tool"]
        assert tool.parameters == []
        assert not {
            "provider",
            "artifact",
            "evidence",
            "resolve_key",
            "store",
            "policy",
            "claims",
        }.intersection(tool.model_dump())
