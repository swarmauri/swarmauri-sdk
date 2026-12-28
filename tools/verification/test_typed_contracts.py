import pytest
from typed_contracts import audit, validate
from swarmauri_experiment_paired import PairedExperiment
from swarmauri_experiment_parallel import ParallelExperiment
from swarmauri_experiment_replay import ReplayExperiment
from swarmauri_experiment_controlled import ControlledExperiment
from swarmauri_experimentrecords_default import ExperimentPlan
from swarmauri_core.experiments.IExperiment import IExperiment
from swarmauri_metric_normalizedhamming import NormalizedHammingMetric
from swarmauri_similarity_simplematching import SimpleMatchingSimilarity
from swarmauri_measurement_disagreement import DisagreementMeasurement
from itertools import product


@pytest.mark.unit
def test_bindings():
    audit()

    class Wrong(PairedExperiment):
        def run(self, plan: str) -> int:
            return 1

    with pytest.raises(TypeError):
        validate(IExperiment, "run", Wrong)


@pytest.mark.unit
def test_binary_identity():
    metric = NormalizedHammingMetric()
    similarity = SimpleMatchingSimilarity()
    measurement = DisagreementMeasurement()
    vectors = list(product((False, True), repeat=4))
    for a, b in product(vectors, repeat=2):
        value = metric.evaluate(a, b)
        assert value == measurement.evaluate(a, b)
        assert value == 1 - similarity.evaluate(a, b)


@pytest.mark.unit
def test_shared_selection_semantics():
    for challenger in product((False, True), repeat=2):
        rows = {
            "a": {"api": True, "docs": False},
            "b": dict(zip(("api", "docs"), challenger, strict=True)),
        }
        plan = ExperimentPlan(
            ("a", "b"),
            rows.__getitem__,
            conditions=lambda key: {"suite": "frozen"},
        )
        for op in (
            PairedExperiment(),
            ControlledExperiment(),
            ReplayExperiment(records=rows),
            ParallelExperiment(),
        ):
            result = op.run(plan)
            assert result.observations == rows
            assert result.selected == ("b" if all(challenger) else "a")
