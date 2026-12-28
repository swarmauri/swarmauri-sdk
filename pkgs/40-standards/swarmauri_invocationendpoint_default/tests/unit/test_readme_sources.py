"""Check the installed distribution and execute the maintained examples."""

from importlib.metadata import distribution
from pathlib import Path
import runpy

import pytest
from swarmauri_invocationendpoint_default import (
    InvocationEndpoint,
    __version__,
)


@pytest.mark.unit
def test_examples_and_distribution(capsys):
    root = Path(__file__).resolve().parents[2] / "docs" / "readme"
    for script in ("quick_start.py", "usage.py"):
        runpy.run_path(str(root / script))
    assert InvocationEndpoint.__name__ in capsys.readouterr().out
    dist = distribution("swarmauri_invocationendpoint_default")
    assert dist.version == __version__
