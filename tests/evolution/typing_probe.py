"""Run with mypy --warn-unused-ignores to prove rejection of wrong subjects."""

from swarmauri_core.evaluator_pools.IStructuredPool import BoundEvaluator
from swarmauri_core.measurements.typed import Pairwise, ScalarMeasurement
from swarmauri_metric_jensenshannon import JensenShannonMetric
from swarmauri_measurement_semantic_retention import SemanticRetentionMeasurement
from swarmauri_evaluator_content_evidence import Content, ContentEvidenceEvaluator

from swarmauri_core.optimizers.IDecisionOptimizer import IDecisionOptimizer
from swarmauri_base.optimizers.decisions import (
    OptimizationContext,
    OptimizationDecision,
)
from swarmauri_optimizer_nsga2 import NSGAIIOptimizer
from swarmauri_selector_elitist import ElitistSelector

check: BoundEvaluator[Content] = ContentEvidenceEvaluator()
bad: BoundEvaluator[str] = ContentEvidenceEvaluator()  # type: ignore[assignment]
measurement: ScalarMeasurement[tuple[float, ...]] = SemanticRetentionMeasurement()
metric: Pairwise[tuple[float, ...]] = JensenShannonMetric()

opt: IDecisionOptimizer[OptimizationContext, OptimizationDecision] = NSGAIIOptimizer()
wrong: IDecisionOptimizer[OptimizationContext, OptimizationDecision] = ElitistSelector()  # type: ignore[assignment]
