import pytest

from swarmauri_base.workflows import (
    EdgeDefinition,
    GraphDefinition,
    NodeDefinition,
)

pytestmark = pytest.mark.unit


def test_graph_rejects_invalid_references_without_creating_registry():
    with pytest.raises(ValueError):
        GraphDefinition(
            "graph",
            "v1",
            (NodeDefinition("A", "service-A"),),
            (EdgeDefinition("A-to-B", "A", "B"),),
        )
