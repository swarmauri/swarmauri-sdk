"""Shared benchmark adapters. Units and policies live in SDK components."""

from swarmauri_measurement_mean import MeanMeasurement
from swarmauri_measurement_percentile import PercentileMeasurement
from swarmauri_measurement_psnr import PSNRMeasurement
from swarmauri_measurement_ssim import SSIMMeasurement
from swarmauri_measurement_falsepositiveconfidence import (
    FalsePositiveConfidenceMeasurement,
)
from swarmauri_measurement_falsepositiverate import (
    FalsePositiveRateMeasurement,
)
from swarmauri_measurement_payloadrecovery import PayloadRecoveryMeasurement
from swarmauri_measurement_missrate import MissRateMeasurement
from swarmauri_measurement_incorrectpayloadrate import (
    IncorrectPayloadRateMeasurement,
)
from swarmauri_measurement_successcount import SuccessCountMeasurement
from swarmauri_evaluator_watermark_detection import WatermarkDetectionEvaluator
from swarmauri_evaluator_watermark_fidelity import WatermarkFidelityEvaluator


def mean(values):
    return MeanMeasurement(unit="scalar").evaluate(list(values))


def percentile(values, p):
    return PercentileMeasurement(percentile=p)(values)


def quality(src, marked):
    pair = src, marked
    return {"psnr": PSNRMeasurement()(pair), "ssim": SSIMMeasurement()(pair)}


def successes(flags):
    return int(SuccessCountMeasurement()(flags))


def at_target(metric, values):
    policy = WatermarkFidelityEvaluator()
    return successes(
        policy.evaluate({metric: v}).checks[metric] == "pass" for v in values
    )


def recovery(rows, payload="id"):
    pairs = [
        (
            bytes.fromhex(row[payload]),
            None if value is None else bytes.fromhex(value),
        )
        for row, value in rows
    ]
    ratio = PayloadRecoveryMeasurement()(pairs)
    n = len(pairs)
    return dict(
        correct=round(ratio * n),
        miss=round(MissRateMeasurement()(pairs) * n),
        wrong=round(IncorrectPayloadRateMeasurement()(pairs) * n),
        ratio=ratio,
    )


def bounds(hits, n):
    """One-sided Clopper-Pearson limits, 97.5% each across two codecs."""
    lower, upper = FalsePositiveConfidenceMeasurement(alpha=0.025).bounds(
        hits, n
    )
    status = WatermarkDetectionEvaluator().interval(lower, upper).status
    return dict(
        positive=hits,
        n=n,
        ppm=1e6 * FalsePositiveRateMeasurement.from_counts(hits, n),
        lower_ppm=lower * 1e6,
        upper_ppm=upper * 1e6,
        conclusion={
            "pass": "below",
            "fail": "above",
            "unknown": "inconclusive",
        }[status],
    )
