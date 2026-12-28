"""Evaluate a bounded series of caller-supplied evidence snapshots."""

from swarmauri_evaluationrecords_default import (
    EvaluationContext,
    Expectation,
    Evidence,
)
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_base.evaluators.dimensions import Assessment, Criterion


class QualityRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    snapshots: list[
        Assessment[EvaluationContext, Criterion[Expectation, Evidence]]
    ] = Field(
        min_length=1,
        max_length=32,
        description="Aligned assessments in order, target last",
    )
    thresholds: dict[str, float] = Field(default_factory=dict)
    weights: dict[str, float] = Field(default_factory=dict)


def evaluate_quality(root: Path, request: QualityRequest):
    """Compare quality snapshots and suggest verified references."""
    from swarmauri_evaluator_composite import (
        Archive,
        CompositeEvaluator,
        Profile,
    )
    from swarmauri_evaluatorpool_default import EvaluatorPool

    if sum(len(s.criteria) for s in request.snapshots) > 2000:
        raise ValueError("Narrow the assessment to 2000 observations")
    engine = CompositeEvaluator(
        thresholds=request.thresholds,
        weights=request.weights,
    )
    pool = EvaluatorPool()
    pool.initialize()
    try:
        profiles = [
            Profile.from_result(engine.evaluate(snapshot, pool=pool))
            for snapshot in request.snapshots
        ]
    finally:
        pool.shutdown()
    archive = Archive(profiles)
    target = profiles[-1]
    plan = archive.reconcile(target)
    comparisons = []
    for p in profiles[:-1]:
        changes = p.compare(target)
        comparisons.append(
            dict(
                reference=p.identity,
                changes={
                    k: sorted(v) if isinstance(v, set) else v
                    for k, v in changes.items()
                },
            )
        )
    best, worst = archive.bounds()
    return dict(
        source="Caller-supplied observations and evidence levels",
        target=target.report.to_payload(),
        actions=[f.to_payload() for f in target.actions()],
        population=[
            dict(
                subject=p.identity,
                quality=p.vector(),
                cells=p.cells(),
                verdict=p.report.verdict,
            )
            for p in profiles
        ],
        frontier=[p.identity for p in archive.frontier()],
        best=best,
        worst=worst,
        comparisons=comparisons,
        references=[
            dict(
                subject=i,
                evidence={k: v.to_payload() for k, v in rows.items()},
            )
            for i, rows in plan["references"]
        ],
        unresolved=sorted(plan["unresolved"]),
        verify=sorted(plan["verify"]),
    )
