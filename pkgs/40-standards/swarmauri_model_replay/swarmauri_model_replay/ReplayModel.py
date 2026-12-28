from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
from typing import Literal
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.ModelBase import ModelBase


@ComponentBase.register_type(ModelBase, "ReplayModel")
class ReplayModel(TextGenerationModelBase):
    """Replay exact UTF-8 prompt fixtures with deterministic byte
    accounting."""

    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    type: Literal["ReplayModel"] = "ReplayModel"
    records: dict[str, str]

    def encode(self, packet: bytes) -> tuple[int, ...]:
        return tuple(packet)

    def complete(
        self, ids: tuple[int, ...], *, max_tokens: int
    ) -> tuple[str, int, int]:
        response = self.records[bytes(ids).decode()]
        if len(response.encode()) > max_tokens:
            raise ValueError("Replay exceeds budget")
        return response, len(ids), len(response.encode())
