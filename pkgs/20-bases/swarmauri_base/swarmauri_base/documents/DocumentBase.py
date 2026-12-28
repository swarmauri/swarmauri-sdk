from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.vectors.IVector import IVector

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


from swarmauri_values.documents import Document as DocumentData


@ComponentBase.register_model()
class DocumentBase(DocumentData, ComponentBase):
    """Compatibility adapter for registered Document components."""

    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    resource: str | None = Field(
        default=ResourceTypes.DOCUMENT.value, frozen=True
    )
    type: Literal["DocumentBase"] = "DocumentBase"

    embedding: IVector | None = None
