import asyncio
import pytest
from swarmauri_base.evaluator_pools.EvaluatorPoolBase import EvaluatorPoolBase
from swarmauri_base.fitness.records import Objective, Fitness
from swarmauri_evaluator_content_evidence import (
    Content,
    ContentEvidenceEvaluator,
)
from swarmauri_metric_jensenshannon import JensenShannonMetric
from swarmauri_divergence_jensen_shannon import JensenShannonDivergence


def test_structured():
    p = EvaluatorPoolBase()
    p.initialize()
    try:
        subjects = {
            "a": Content("a", "1", (True, True), 4),
            "b": Content("b", "1", (True, False), 1),
        }
        checks = {"meaning": ContentEvidenceEvaluator()}
        reports = p.evaluate_batch(subjects, checks)
        assert reports == asyncio.run(p.evaluate_batch_async(subjects, checks))
        spec = (
            Objective("retention", "fraction"),
            Objective("density", "claims/unit"),
        )
        a, b = [
            Fitness.from_results(spec, (r["meaning"],))
            for r in reports.values()
        ]
        assert sum(a.values) == sum(b.values) and a.feasible and not b.feasible
        with pytest.raises(ValueError):
            Fitness.from_results(
                (Objective("density", "bits"),), (reports["a"]["meaning"],)
            )
        with pytest.raises(RuntimeError):
            p.evaluate_batch({"x": Content("x", "1", (), 3)}, checks)
        with pytest.raises(ValueError):
            Fitness(spec, (1, float("nan")))
        with pytest.raises(ValueError):
            Fitness((spec[0], spec[0]), (1, 1))
    finally:
        p.shutdown()


def test_distance():
    a, b, c = (1.0, 0.0), (0.0, 1.0), (0.5, 0.5)
    d = JensenShannonMetric(unit="bits").evaluate
    js = JensenShannonDivergence(unit="bits").evaluate
    assert d(a, a) == 0 and d(a, b) == d(b, a) == 1
    assert d(a, c) ** 2 == pytest.approx(js(a, c))
    assert d(a, b) <= d(a, c) + d(c, b)


def test_unknown_evidence_is_ineligible():
    result = ContentEvidenceEvaluator().evaluate(Content("c", "r", (True,), 4))
    spec = (Objective("density", "claims/unit"),)
    assert not Fitness.from_results(
        spec, (result.revised(verdict="indeterminate"),)
    ).feasible
    with pytest.raises(ValueError):
        Fitness.from_results(spec, (result, result))
