from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
from typing import Literal
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.ModelBase import ModelBase


@ComponentBase.register_type(ModelBase, "TransformersModel")
class TransformersModel(TextGenerationModelBase):
    """Generate text using an injected local Transformers engine
    without retries."""

    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    type: Literal["TransformersModel"] = "TransformersModel"
    engine: object

    def encode(self, packet: bytes) -> tuple[int, ...]:
        return self.engine.encode(packet)

    def complete(
        self, ids: tuple[int, ...], *, max_tokens: int
    ) -> tuple[str, int, int]:
        return self.engine.complete(ids, max_tokens=max_tokens)
