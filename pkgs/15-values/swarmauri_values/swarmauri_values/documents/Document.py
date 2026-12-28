from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.documents.IDocument import IDocument
from swarmauri_values.vectors import Vector

from pydantic import BaseModel
from uuid import uuid4


class Document(IDocument, BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    content: str
    metadata: dict = Field(default_factory=dict)
    embedding: Vector | None = None
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["Document"] = "Document"

    def get_content(self) -> str:
        return self.content
