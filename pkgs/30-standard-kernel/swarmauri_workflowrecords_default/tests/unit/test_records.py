"""Verify record ownership, registration, and public payloads."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import inspect

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.workflows import (
    INodeDefinition,
    IEdgeDefinition,
    IGraphDefinition,
    IServiceBinding,
)
from swarmauri_base.workflows import (
    NodeDefinitionBase,
    EdgeDefinitionBase,
    GraphDefinitionBase,
    ServiceBindingBase,
)
from swarmauri_workflowrecords_default import (
    NodeDefinition,
    EdgeDefinition,
    GraphDefinition,
    ServiceBinding,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [
        (
            NodeDefinition,
            NodeDefinitionBase,
            INodeDefinition,
            "swarmauri.node_definitions",
        ),
        (
            EdgeDefinition,
            EdgeDefinitionBase,
            IEdgeDefinition,
            "swarmauri.edge_definitions",
        ),
        (
            GraphDefinition,
            GraphDefinitionBase,
            IGraphDefinition,
            "swarmauri.graph_definitions",
        ),
        (
            ServiceBinding,
            ServiceBindingBase,
            IServiceBinding,
            "swarmauri.service_bindings",
        ),
    ],
)
def test_ownership(leaf, base, contract, group):
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution(
        "swarmauri_workflowrecords_default"
    ).entry_points.select(group=group, name=leaf.__name__)
    assert entry.load() is leaf


@pytest.mark.parametrize("name", ["quick_start", "usage"])
def test_examples(name):
    item = runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / (name + ".py"))
    )["item"]
    assert item == item.revised()
    assert "type" not in item.to_payload()
    with pytest.raises(ValueError):
        item.type = "changed"


def test_graph_rejects_invalid_references_without_creating_registry():
    with pytest.raises(ValueError):
        GraphDefinition(
            "graph",
            "v1",
            (NodeDefinition("A", "service-A"),),
            (EdgeDefinition("A-to-B", "A", "B"),),
        )
