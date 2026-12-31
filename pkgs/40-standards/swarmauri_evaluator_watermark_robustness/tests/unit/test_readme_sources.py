"""Check the installed distribution, examples and numerical behavior."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_evaluator_watermark_robustness import (
    WatermarkRobustnessEvaluator as Provider,
)

pytestmark = pytest.mark.unit


def test_entry_point():
    dist = distribution("swarmauri_evaluator_watermark_robustness")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="WatermarkRobustnessEvaluator"
    )
    assert entry.load() is Provider


@pytest.mark.parametrize("script", ["quick_start", "usage"])
def test_examples(script):
    path = (
        Path(__file__).resolve().parents[2] / "docs/readme" / (script + ".py")
    )
    runpy.run_path(str(path))


def test_policy():
    policy = Provider(thresholds={"original": 0.5})
    assert policy.evaluate({}).status == "unknown"
    with pytest.raises(ValueError):
        Provider(thresholds={"invalid": 1})
    with pytest.raises(ValueError):
        policy.evaluate({"original": float("nan")})


def test_combined_transforms_are_independent():
    policy = Provider(
        thresholds={"screenshot": 0.95, "rotation_screenshot_jpeg85": 0.95}
    )
    assert policy.evaluate({"screenshot": 1}).status == "unknown"
    assert (
        policy.evaluate(
            {"screenshot": 1, "rotation_screenshot_jpeg85": 0.94}
        ).status
        == "fail"
    )
