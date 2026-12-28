"""Bind a graph-local node to a service-registry name."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.workflows import NodeDefinitionBase


@ComponentBase.register_type(NodeDefinitionBase, "NodeDefinition")
class NodeDefinition(NodeDefinitionBase):
    """Bind a graph-local node to a service-registry name."""

    type: Literal["NodeDefinition"] = "NodeDefinition"
