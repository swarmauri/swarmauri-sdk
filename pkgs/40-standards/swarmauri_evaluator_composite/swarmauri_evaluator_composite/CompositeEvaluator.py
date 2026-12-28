"""Compose independent dimension reports through the structured pool."""

import swarmauri_evaluationrecords_default as default_records

from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators import CompositeEvaluatorBase
from swarmauri_base.evaluators.dimensions import (
    Assessment,
    DimensionEvaluatorBase,
)
from swarmauri_evaluationrecords_default import (
    CheckResult,
    Evidence,
    Expectation,
    EvaluationObservation,
    Finding,
)
from swarmauri_evaluatorpool_default import EvaluatorPool
from swarmauri_evaluator_missingness import MissingnessEvaluator, WorkCheck
from swarmauri_evaluator_correctness import CorrectnessEvaluator
from swarmauri_evaluator_consistency import ConsistencyEvaluator
from swarmauri_evaluator_conformance import ConformanceEvaluator
from swarmauri_evaluator_coverage import CoverageEvaluator
from swarmauri_evaluator_freshness import FreshnessEvaluator
from swarmauri_evaluator_redundancy import RedundancyEvaluator
from swarmauri_evaluator_drift import DriftEvaluator
from swarmauri_evaluator_verifiability import VerifiabilityEvaluator


class _Presence(DimensionEvaluatorBase):
    """Map observed presence flags onto the existing work checklist."""

    records = default_records

    dimension = "missingness"
    measurement = MissingnessEvaluator
    action = "Supply the missing capability"

    def measure(self, observations):
        flags = []
        for values in observations:
            if len(values) != 1 or type(values[0]) is not bool:
                raise ValueError("Expected one presence flag")
            flags.append(values[0])
        check = WorkCheck(
            requirements={str(i) for i in range(len(flags))},
            satisfied={str(i) for i, flag in enumerate(flags) if flag},
        )
        return MissingnessEvaluator().evaluate(check).percentage / 100, flags


PROVIDERS = {
    "missingness": _Presence,
    "correctness": CorrectnessEvaluator,
    "consistency": ConsistencyEvaluator,
    "conformance": ConformanceEvaluator,
    "coverage": CoverageEvaluator,
    "freshness": FreshnessEvaluator,
    "redundancy": RedundancyEvaluator,
    "drift": DriftEvaluator,
    "verifiability": VerifiabilityEvaluator,
}


@ComponentBase.register_type(CompositeEvaluatorBase, "CompositeEvaluator")
class CompositeEvaluator(CompositeEvaluatorBase):
    """Dispatch selected dimensions and apply noncompensatory quality gates."""

    records = default_records

    type: Literal["CompositeEvaluator"] = "CompositeEvaluator"
    thresholds: dict[str, float] = Field(default_factory=dict)
    weights: dict[str, float] = Field(default_factory=dict)

    def evaluate(self, subject: Assessment, *, pool=None, **kwargs):
        from math import isfinite

        names = sorted({r.dimension for r in subject.criteria})
        if set(names) - PROVIDERS.keys():
            raise ValueError("Unsupported dimension")
        if (self.thresholds.keys() | self.weights.keys()) - set(names):
            raise ValueError("No criteria for configured dimension")
        if any(not 0 <= v <= 1 for v in self.thresholds.values()):
            raise ValueError("Threshold outside [0,1]")
        if any(not isfinite(v) or v <= 0 for v in self.weights.values()):
            raise ValueError("Expected positive finite weights")
        managed = pool is None
        if managed:
            pool = EvaluatorPool()
            pool.initialize()
        try:
            reports = pool.evaluate_structured(
                subject, {name: PROVIDERS[name]() for name in names}
            )
        finally:
            if managed:
                pool.shutdown()
        children = list(reports.values())
        scope = self.aggregate(subject.context, children)
        context = subject.context
        for name, minimum in sorted(self.thresholds.items()):
            report = reports[name]
            key = f"gate:{name}"
            score = report.score if report.coverage == 1 else None
            outcome = (
                "unknown"
                if score is None
                else ("pass" if score >= minimum else "fail")
            )
            finding = (
                None
                if outcome == "pass"
                else Finding(
                    key,
                    name,
                    "verify" if score is None else "blocker",
                    "Complete observations"
                    if score is None
                    else f"Raise {name} quality to {minimum}",
                    f"Recompute {name}",
                    name,
                )
            )
            children.append(
                CheckResult(
                    Expectation(key, f"Quality >= {minimum}", context.policy),
                    outcome,
                    "Minimum quality with full evidence",
                    EvaluationObservation(
                        str(score),
                        Evidence(
                            name,
                            context.subject.revision,
                            "aggregate",
                            "observed",
                        ),
                    ),
                    finding,
                )
            )
        report = self.aggregate(context, children)
        raw = {
            k: v for r in reports.values() for k, v in r.measurements.items()
        }
        score = None
        if self.weights and all(
            reports[d].coverage == 1 for d in self.weights
        ):
            score = sum(
                reports[d].score * w for d, w in self.weights.items()
            ) / sum(self.weights.values())
        return report.revised(
            coverage=scope.coverage,
            measurements=raw,
            units={k: "fraction" for k in raw},
            score=score,
            scale="weighted quality" if score is not None else None,
        )
