"""Validate installed discovery and executable examples."""

import subprocess
import sys
from importlib.metadata import distribution
from pathlib import Path

import pytest
from swarmauri_watermark_hybrid import HybridWatermark


@pytest.mark.unit
def test_entry_point():
    assert distribution("swarmauri_watermark_hybrid").version == "0.1.0"
    (entry,) = distribution("swarmauri_watermark_hybrid").entry_points.select(
        group="swarmauri.watermarks", name="HybridWatermark"
    )
    assert entry.load() is HybridWatermark
    from swarmauri_base.watermarks import DwtDctWatermarkBase

    assert HybridWatermark.__bases__ == (DwtDctWatermarkBase,)
    dist = distribution("swarmauri_watermark_hybrid")
    assert not any("trustmark" in req.lower() for req in dist.requires)
    assert len(dist.entry_points.select(group="swarmauri.watermarks")) == 1


@pytest.mark.unit
@pytest.mark.parametrize(
    "script,expected", [("quick_start", "Watermark"), ("usage", "True")]
)
def test_examples(script, expected):
    path = (
        Path(__file__).resolve().parents[2] / "docs/readme" / (script + ".py")
    )
    result = subprocess.run(
        [sys.executable, str(path)], capture_output=True, text=True, timeout=45
    )
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip().splitlines()[-1] == expected
