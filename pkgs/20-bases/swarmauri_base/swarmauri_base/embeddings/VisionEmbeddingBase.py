from typing import Literal

from pydantic import Field
from swarmauri_core.embeddings.IVisionEmbedding import IVisionEmbedding

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class VisionEmbeddingBase(IVisionEmbedding, ComponentBase):
    """Shared identity for VisionEmbedding variants."""

    resource: str = Field(default=ResourceTypes.EMBEDDING.value, frozen=True)
    type: Literal["VisionEmbeddingBase"] = "VisionEmbeddingBase"
