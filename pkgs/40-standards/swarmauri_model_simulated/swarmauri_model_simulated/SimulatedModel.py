from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
from typing import Literal
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.ModelBase import ModelBase


@ComponentBase.register_type(ModelBase, "SimulatedModel")
class SimulatedModel(TextGenerationModelBase):
    """Simulate generation with a start token and one synthetic
    token per byte."""

    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    type: Literal["SimulatedModel"] = "SimulatedModel"

    def encode(self, packet: bytes) -> tuple[int, ...]:
        return (256, *packet)

    def complete(
        self, ids: tuple[int, ...], *, max_tokens: int
    ) -> tuple[str, int, int]:
        return "simulated", len(ids), max_tokens
