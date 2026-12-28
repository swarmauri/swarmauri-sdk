from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.EmbeddingResultBase import EmbeddingResultBase


@ComponentBase.register_type(EmbeddingResultBase, "EmbeddingResult")
class EmbeddingResult(EmbeddingResultBase):
    """Default EmbeddingResult implementation."""

    type: Literal["EmbeddingResult"] = "EmbeddingResult"
