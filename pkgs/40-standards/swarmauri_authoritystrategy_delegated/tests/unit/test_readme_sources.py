"""Check the installed distribution and execute the maintained examples."""

from importlib.metadata import distribution
from pathlib import Path
import runpy

import pytest
from swarmauri_authoritystrategy_delegated import (
    DelegatedAuthorityStrategy,
    __version__,
)


@pytest.mark.unit
def test_examples_and_distribution(capsys):
    root = Path(__file__).resolve().parents[2] / "docs" / "readme"
    for script in ("quick_start.py", "usage.py"):
        runpy.run_path(str(root / script))
    assert DelegatedAuthorityStrategy.__name__ in capsys.readouterr().out
    dist = distribution("swarmauri_authoritystrategy_delegated")
    assert dist.version == __version__
    (entry,) = [
        e
        for e in dist.entry_points
        if e.group == "swarmauri.authority_strategies"
    ]
    assert entry.load() is DelegatedAuthorityStrategy
