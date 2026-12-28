"""The approved interface list is independent of discovered package counts."""

from importlib import import_module
from importlib.metadata import distribution

import pytest
from typed_contracts import bindings
from swarmauri_core import measurements as m
from swarmauri_core.measurements import contracts

DOMAINS = {
    "Unary": {
        "ConfusionMatrix": "precision",
        "ProbabilityDistribution": "shannonentropy",
        "BinaryVector": "prevalence",
        "Observation": "observationagreement",
        "Dataset": "missingness",
        "EvaluationProfile": "profilemean",
    },
    "Binary": {
        "QuantityComparison": "speedup",
        "BinaryVectorComparison": "disagreement",
        "SetComparison": "setoverlap",
        "DistributionComparison": "variation",
    },
    "Pairwise": {
        "VectorPairwise": "maxdeviation",
        "DistributionPairwise": "probabilityoverlap",
    },
}


@pytest.mark.unit
@pytest.mark.parametrize("arity", DOMAINS)
def test_original_measurement_inventory(arity):
    parent = getattr(m, f"I{arity}Measurement")
    for name, slug in DOMAINS[arity].items():
        interface = getattr(contracts, f"I{name}Measurement")
        assert parent in interface.__mro__
        assert m.IMeasurement in interface.__mro__
        (entry,) = distribution(
            "swarmauri_measurement_" + slug
        ).entry_points.select(group="swarmauri.measurements")
        assert interface in entry.load().__mro__
    assert m.IMeasurement in m.INullaryMeasurement.__mro__


@pytest.mark.unit
def test_original_families_and_approved_replacements():
    interfaces = {module.rsplit(".", 1)[1] for module, _, _, _ in bindings()}
    assert (
        set(
            """IBinaryVectorMetric IRealVectorMetric IProbabilityDivergence
    IBinaryVectorSimilarity ITextGenerationModel IEmbeddingModel
    IRepositoryEvaluator ICandidateEvaluator IControlledExperiment
    IBenchmark IMultiObjectiveOptimizer IHoldoutExperiment""".split()
        )
        <= interfaces
    )
    providers = {pkg for _, _, pkg, _ in bindings()}
    for suffix in """experiment_paired experiment_holdout experiment_replay
        experiment_controlled experiment_parallel experiment_convergence
        benchmark_evolution benchmark_pythonbindings
        benchmark_repositorydevelopment
        model_simulated model_replay model_transformers model_boundedllama
        model_qwencoder policy_tokenbudget policy_negativeknowledge""".split():
        assert "swarmauri_" + suffix in providers
    for suffix, command in [
        ("repo_review", "repo-review"),
        ("review_bench", "swarmauri-review-bench"),
    ]:
        package = "swarmauri_plugin_" + suffix
        import_module(package)
        (launcher,) = distribution(package).entry_points.select(
            group="console_scripts", name=command
        )
        assert callable(launcher.load())
