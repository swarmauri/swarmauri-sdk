from dataclasses import dataclass
from typing import Literal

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
