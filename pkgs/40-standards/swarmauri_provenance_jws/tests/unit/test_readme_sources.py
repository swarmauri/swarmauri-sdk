from importlib.metadata import distribution
from pathlib import Path
from runpy import run_path
import pytest
from swarmauri_provenance_jws import JwsProvenance, __version__


@pytest.mark.example
@pytest.mark.parametrize("source", ["quick_start", "usage"])
def test_readme(source):
    dist = distribution("swarmauri_provenance_jws")
    assert dist.version == __version__
    assert any(
        ep.group == "swarmauri.provenance" and ep.load() is JwsProvenance
        for ep in dist.entry_points
    )
    run_path(
        str(
            Path(__file__).resolve().parents[2]
            / "docs"
            / "readme"
            / (source + ".py")
        )
    )
