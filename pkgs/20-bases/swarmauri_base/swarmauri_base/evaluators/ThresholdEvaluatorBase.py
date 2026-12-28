"""Directional criteria with explicit handling of unavailable evidence."""

from swarmauri_base.ComponentBase import ComponentBase
from dataclasses import dataclass
from math import isfinite, isnan
from numbers import Real
from typing import ClassVar, Literal, Mapping
from pydantic import model_validator
from .StructuredEvaluatorBase import StructuredEvaluatorBase

Status = Literal["pass", "fail", "unknown"]


@dataclass(frozen=True)
class AssessmentResult:
    dimension: str
    status: Status
    checks: dict[str, Status]
    observed: dict[str, float | None]
    thresholds: dict[str, float]

    @classmethod
    def combine(
        cls,
        dimension: str,
        checks: dict[str, Status],
        observed=None,
        thresholds=None,
    ):
        if not checks:
            raise ValueError("No criteria configured")
        if any(v not in ("pass", "fail", "unknown") for v in checks.values()):
            raise ValueError("Unrecognized assessment status")
        status = (
            "fail"
            if "fail" in checks.values()
            else "unknown"
            if "unknown" in checks.values()
            else "pass"
        )
        return cls(dimension, status, checks, observed or {}, thresholds or {})


@ComponentBase.register_model()
class ThresholdEvaluatorBase(StructuredEvaluatorBase):
    """Evaluate configured criteria only. Preserve missing observations."""

    dimension: ClassVar[str]
    lower_is_better: ClassVar[frozenset[str]] = frozenset()
    metrics: ClassVar[frozenset[str]]
    thresholds: dict[str, float]

    @staticmethod
    def _in_domain(name: str, value: float) -> bool:
        if name in {"ssim", "ms_ssim"}:
            return -1 <= value <= 1
        if name in {
            "psnr",
            "lpips",
            "delta_e",
            "mean_delta",
            "maximum_payload",
            "bits_per_pixel",
            "embedding_ms",
            "extraction_ms",
            "render_ms",
            "latency_ms",
            "throughput",
            "peak_bytes",
        }:
            return value >= 0
        return 0 <= value <= 1

    @model_validator(mode="after")
    def validate_thresholds(self):
        if not self.thresholds or not self.thresholds.keys() <= self.metrics:
            raise ValueError("Expected supported, nonempty thresholds")
        if not all(
            isfinite(x) and self._in_domain(k, x)
            for k, x in self.thresholds.items()
        ):
            raise ValueError("Threshold outside metric domain")
        return self

    def evaluate(
        self, subject: Mapping[str, float | None], **kwargs
    ) -> AssessmentResult:
        self.validate_thresholds()
        observed = {}
        checks = {}
        for name, limit in self.thresholds.items():
            value = subject.get(name)
            if value is None:
                checks[name] = "unknown"
                observed[name] = None
                continue
            if (
                isinstance(value, bool)
                or not isinstance(value, Real)
                or isnan(value)
                or not self._in_domain(name, value)
                or (not isfinite(value) and not (name == "psnr" and value > 0))
            ):
                raise ValueError(f"Invalid evidence for {name}")
            observed[name] = float(value)
            passed = (
                value <= limit
                if name in self.lower_is_better
                else value >= limit
            )
            checks[name] = "pass" if passed else "fail"
        return AssessmentResult.combine(
            self.dimension, checks, observed, dict(self.thresholds)
        )
