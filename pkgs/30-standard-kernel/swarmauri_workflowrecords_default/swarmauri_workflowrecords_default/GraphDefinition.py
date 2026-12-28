"""Describe a graph independently of scheduling or transport."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.workflows import GraphDefinitionBase
from .NodeDefinition import NodeDefinition
from .EdgeDefinition import EdgeDefinition


@ComponentBase.register_type(GraphDefinitionBase, "GraphDefinition")
class GraphDefinition(GraphDefinitionBase):
    """Describe a graph independently of scheduling or transport."""

    type: Literal["GraphDefinition"] = "GraphDefinition"
    nodes: tuple[NodeDefinition, ...]
    edges: tuple[EdgeDefinition, ...]
