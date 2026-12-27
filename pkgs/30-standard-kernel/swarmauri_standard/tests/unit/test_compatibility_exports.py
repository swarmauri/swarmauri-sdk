import importlib
from pathlib import Path


def test_metric_identity():
    from swarmauri_metric_hamming.HammingMetric import HammingMetric
    from swarmauri_standard.metrics.HammingMetric import (
        HammingMetric as legacy,
    )

    assert issubclass(legacy, HammingMetric)
    assert legacy().distance(["1"], [1]) == 1.0
    assert legacy().distances([[1]], [[1]]) == [[0.0]]
    assert HammingMetric().distance(["1"], [1]) == 0.0


def test_image_exports():
    for path in (Path(__file__).parents[2] / "swarmauri_standard/utils").glob(
        "*_to_*.py"
    ):
        old = importlib.import_module(f"swarmauri_standard.utils.{path.stem}")
        new = importlib.import_module(f"swarmauri_utils_image.{path.stem}")
        assert getattr(old, path.stem) is getattr(new, path.stem)
