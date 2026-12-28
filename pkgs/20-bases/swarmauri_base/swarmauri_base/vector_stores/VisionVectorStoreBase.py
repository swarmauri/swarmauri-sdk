from typing import Literal

from pydantic import Field
from swarmauri_core.vector_stores.IVisionVectorStore import IVisionVectorStore

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class VisionVectorStoreBase(IVisionVectorStore, ComponentBase):
    """Shared identity for VisionVectorStore variants."""

    resource: str = Field(
        default=ResourceTypes.VECTOR_STORE.value, frozen=True
    )
    type: Literal["VisionVectorStoreBase"] = "VisionVectorStoreBase"
