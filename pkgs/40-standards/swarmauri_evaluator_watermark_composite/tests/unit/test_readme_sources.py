"""Check the installed distribution, examples and numerical behavior."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_evaluator_watermark_composite import (
    WatermarkCompositeEvaluator as Provider,
)

pytestmark = pytest.mark.unit


def test_entry_point():
    dist = distribution("swarmauri_evaluator_watermark_composite")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="WatermarkCompositeEvaluator"
    )
    assert entry.load() is Provider


@pytest.mark.parametrize("script", ["quick_start", "usage"])
def test_examples(script):
    path = (
        Path(__file__).resolve().parents[2] / "docs/readme" / (script + ".py")
    )
    runpy.run_path(str(path))


def test_missing():
    assert Provider(required=("fidelity",)).evaluate([]).status == "unknown"
    with pytest.raises(ValueError):
        Provider().evaluate([])


def test_missing_and_failed_dimensions():
    from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
        AssessmentResult,
    )

    policy = Provider(required=("fidelity", "robustness"))
    good = AssessmentResult.combine("fidelity", {"psnr": "pass"})
    failed = AssessmentResult.combine("fidelity", {"psnr": "fail"})
    assert policy.evaluate([good]).status == "unknown"
    assert policy.evaluate([failed]).status == "fail"
    with pytest.raises(ValueError):
        AssessmentResult.combine("fidelity", {"psnr": "unrecognized"})
    with pytest.raises(ValueError):
        policy.evaluate([good, failed])
