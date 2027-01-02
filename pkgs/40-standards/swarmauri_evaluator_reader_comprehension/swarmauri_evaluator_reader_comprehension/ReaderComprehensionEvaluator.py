from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from statistics import mean
from swarmauri_base.measurements.observations import numbers, flags
from swarmauri_measurement_paired_bootstrap import PairedBootstrapMeasurement


@dataclass(frozen=True)
class Reading:
    status: str
    readers: int
    pairs: int
    changes: dict


@ComponentBase.register_type(
    StructuredEvaluatorBase, "ReaderComprehensionEvaluator"
)
class ReaderComprehensionEvaluator(StructuredEvaluatorBase):
    """Compare matched reader outcomes and elapsed time."""

    type: Literal["ReaderComprehensionEvaluator"] = (
        "ReaderComprehensionEvaluator"
    )

    def evaluate(self, subject, *, resamples=2000, seed=814):
        if not subject:
            return Reading("unmeasured", 0, 0, {})
        grouped = {}
        for key, (before, after) in subject.items():
            if (
                not isinstance(key, tuple)
                or len(key) != 2
                or any(not isinstance(k, str) or not k.strip() for k in key)
            ):
                raise ValueError("Expected reader and task IDs")
            for accuracy, success, seconds in (before, after):
                numbers([accuracy], low=0, high=1)
                flags([success])
                if numbers([seconds])[0] <= 0:
                    raise ValueError("Expected positive reading time")
            grouped.setdefault(key[0], []).append((before, after))
        changes = {}
        for j, name in enumerate(("accuracy", "success", "seconds")):
            data = {
                reader: tuple(
                    mean(float(pair[i][j]) for pair in rows) for i in (0, 1)
                )
                for reader, rows in grouped.items()
            }
            changes[name] = PairedBootstrapMeasurement().evaluate(
                data, seed=seed, resamples=resamples
            )
        return Reading("observed", len(grouped), len(subject), changes)
