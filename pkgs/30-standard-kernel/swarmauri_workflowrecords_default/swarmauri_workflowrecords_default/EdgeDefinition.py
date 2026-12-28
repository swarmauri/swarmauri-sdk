"""Connect graph nodes without granting authority."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.workflows import EdgeDefinitionBase


@ComponentBase.register_type(EdgeDefinitionBase, "EdgeDefinition")
class EdgeDefinition(EdgeDefinitionBase):
    """Connect graph nodes without granting authority."""

    type: Literal["EdgeDefinition"] = "EdgeDefinition"
