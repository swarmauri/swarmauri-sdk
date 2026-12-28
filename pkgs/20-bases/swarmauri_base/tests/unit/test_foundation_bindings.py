"""Check public aliases, local execution handles and safe projections."""

import pytest

from swarmauri_core.experiments import IExperiment
from swarmauri_base.benchmarks import BenchmarkBinding, BenchmarkPlan
from swarmauri_base.experiments import ExperimentBinding, ExperimentPlan
from swarmauri_base.model_providers import (
    ProviderConnectionConfig,
    ResolvedProviderConnection,
)
from swarmauri_base.measurements import (
    PairwiseMeasurementBase,
    PairwiseMeasurementMixin,
)
from swarmauri_base.measurements.pairwise import (
    DistanceCompatibility,
    DistanceCompatibilityMixin,
    PairwiseOperations,
)
from swarmauri_base.metrics.MetricBase import MetricBase

pytestmark = pytest.mark.unit


def test_runtime_plans_serialize_only_portable_data():
    class Runner(IExperiment):
        def run(self, plan):
            return plan.evaluate(plan.candidates[0])

    assert ExperimentPlan is ExperimentBinding
    assert BenchmarkPlan is BenchmarkBinding
    task = ExperimentPlan(("one",), lambda name: {"ok": name == "one"})
    plan = BenchmarkBinding(Runner(), (task,))
    assert plan.revised().experiment.run(task.revised()) == {"ok": True}
    for binding in (task, plan):
        assert (
            binding.model_dump_json() == binding.portable().model_dump_json()
        )
        assert binding.model_dump() == binding.portable().model_dump()
    updated = task.model_copy(update={"candidates": ("two",)})
    copied = plan.model_copy(update={"tasks": (updated,)})
    assert updated.portable().candidates == ("two",)
    assert copied.portable().tasks[0].candidates == ("two",)
    assert copied.model_dump(mode="json") == {
        "tasks": [{"candidates": ["two"]}]
    }
    assert plan.portable().tasks[0].candidates == ("one",)
    assert task.revised(candidates=("two",)).portable().candidates == ("two",)


def test_resolved_credentials_stay_local():
    assert ProviderConnectionConfig is ResolvedProviderConnection
    connection = ResolvedProviderConnection(
        endpoint="https://example.org?token=secret",
        headers={"Authorization": "secret"},
        query={"key": "secret"},
        transport_options={"password": "secret"},
        auth_context="secret",
    )
    assert connection.resolved_url().endswith("?token=secret&key=secret")
    assert "secret" not in repr(connection) + connection.model_dump_json()
    with pytest.raises(ValueError):
        connection.portable()


def test_legacy_distance_provider_keeps_its_batch_dispatch():
    assert PairwiseMeasurementBase is PairwiseMeasurementMixin
    assert DistanceCompatibility is DistanceCompatibilityMixin

    class LegacyMetric(PairwiseOperations, MetricBase):
        def distance(self, x, y):
            return abs(x - y)

        def distances(self, x, y):
            return [self.distance(a, b) for a, b in zip(x, y)]

    metric = LegacyMetric()
    assert metric.distances([0, 3], [1, 4]) == [1, 1]
    assert metric.evaluate_many([0, 3], iter([1, 4])) == [[1, 4], [2, 1]]
    assert metric.check_symmetry(1, 2)
