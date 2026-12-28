"""Shared values keep their existing discovery keys across providers."""

from importlib.metadata import distribution
import pytest
from swarmauri_base._record_factory import record_factory

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "group,name",
    [
        ("swarmauri.model_capabilities", "ModelCapabilities"),
        ("swarmauri.embedding_requests", "EmbeddingRequest"),
        ("swarmauri.embedding_results", "EmbeddingResult"),
        ("swarmauri.generation_requests", "GenerationRequest"),
        ("swarmauri.generation_results", "GenerationResult"),
        ("swarmauri.live_capabilities", "LiveCapabilities"),
        ("swarmauri.live_configs", "LiveConfig"),
        ("swarmauri.proposed_tool_calls", "ProposedToolCall"),
        ("swarmauri.tool_steps", "ToolStep"),
        ("swarmauri.tool_step_results", "ToolStepResult"),
        ("swarmauri.experiment_plans", "ExperimentPlan"),
        ("swarmauri.experiment_results", "ExperimentResult"),
        ("swarmauri.holdout_results", "HoldoutResult"),
    ],
)
def test_shared_value_factory(group, name):
    (entry,) = distribution("swarmauri-base").entry_points.select(
        group=group, name=name
    )
    cls = entry.load()
    (base,) = cls.__bases__
    assert record_factory(base, group) is cls
