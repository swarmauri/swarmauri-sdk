from swarmauri_base.experiments.ExperimentPlan import ExperimentPlan
from swarmauri_base.model_providers.ProviderConnectionConfig import (
    ProviderConnectionConfig,
)
from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
from swarmauri_values.tools import ApprovalSettings
import pytest

pytestmark = pytest.mark.unit


def test_projections():
    assert ExperimentPlan(("one",), lambda _: {}).portable().model_dump() == {
        "candidates": ("one",)
    }
    cfg = ProviderConnectionConfig(
        endpoint="https://example.org",
        headers={"Authorization": "secret"},
        query={"key": "secret"},
        auth_context="secret",
    )
    assert cfg.portable().model_dump() == {"endpoint": "https://example.org"}
    assert isinstance(ToolExecutionPolicy(), ApprovalSettings)
