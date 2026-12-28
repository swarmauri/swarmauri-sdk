import pytest
from swarmauri.plugin_citizenship_registry import (
    PluginCitizenshipRegistry as Registry,
)


@pytest.mark.unit
def test_review_components():
    assert (
        Registry.FIRST_CLASS_REGISTRY[
            "swarmauri.evaluators.MissingnessEvaluator"
        ]
        == "swarmauri_evaluator_missingness.MissingnessEvaluator"
    )
    assert (
        Registry.FIRST_CLASS_REGISTRY[
            "swarmauri.evaluators.PackageReadinessEvaluator"
        ]
        == "swarmauri_evaluator_package_readiness.PackageReadinessEvaluator"
    )
    assert (
        Registry.SECOND_CLASS_REGISTRY["swarmauri.toolkits.ReviewToolkit"]
        == "swarmauri_toolkit_review.ReviewToolkit"
    )
