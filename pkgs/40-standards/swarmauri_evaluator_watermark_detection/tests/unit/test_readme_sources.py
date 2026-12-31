"""Check the installed distribution, examples and numerical behavior."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_evaluator_watermark_detection import (
    WatermarkDetectionEvaluator as Provider,
)

pytestmark = pytest.mark.unit


def test_entry_point():
    dist = distribution("swarmauri_evaluator_watermark_detection")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="WatermarkDetectionEvaluator"
    )
    assert entry.load() is Provider


@pytest.mark.parametrize("script", ["quick_start", "usage"])
def test_examples(script):
    path = (
        Path(__file__).resolve().parents[2] / "docs/readme" / (script + ".py")
    )
    runpy.run_path(str(path))


def test_policy():
    policy = Provider(thresholds={"precision": 0.5})
    assert policy.evaluate({}).status == "unknown"
    with pytest.raises(ValueError):
        Provider(thresholds={"invalid": 1})
    with pytest.raises(ValueError):
        policy.evaluate({"precision": float("nan")})


def test_interval_requires_valid_probability_and_policy():
    with pytest.raises(ValueError):
        Provider(thresholds={"false_positive": -0.1})
    with pytest.raises(ValueError):
        Provider().evaluate({"false_positive": 1.1})
    with pytest.raises(ValueError):
        Provider().interval(0.2, 0.1)
    with pytest.raises(ValueError):
        Provider(thresholds={"recall": 0.99}).interval(0, 1)
