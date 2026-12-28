from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.EmbeddingRequestBase import EmbeddingRequestBase


@ComponentBase.register_type(EmbeddingRequestBase, "EmbeddingRequest")
class EmbeddingRequest(EmbeddingRequestBase):
    """Default EmbeddingRequest implementation."""

    type: Literal["EmbeddingRequest"] = "EmbeddingRequest"
