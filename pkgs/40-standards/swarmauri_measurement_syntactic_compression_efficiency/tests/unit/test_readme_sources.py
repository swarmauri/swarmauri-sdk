from importlib import metadata
from pathlib import Path
from runpy import run_path

import pytest


@pytest.mark.unit
def test_readme_example_sources(capsys):
    root = Path(__file__).resolve().parents[2]
    for name in ("quick_start.py", "usage.py"):
        source = root / "docs" / "readme" / name
        run_path(str(source))
        output = capsys.readouterr().out.strip()
        assert output
        if name == "quick_start.py":
            assert output == "0.75"


@pytest.mark.unit
def test_component_entry_point():
    distribution = metadata.distribution(
        "swarmauri_measurement_syntactic_compression_efficiency"
    )
    assert distribution.version == "0.1.0"
    entry = next(
        ep
        for ep in distribution.entry_points
        if ep.group == "swarmauri.measurements"
        and ep.name == "SyntacticCompressionEfficiencyMeasurement"
    )
    assert entry.load().__name__ == "SyntacticCompressionEfficiencyMeasurement"
