from pydantic import Field
from swarmauri_core.tools.IParameter import IParameter

from pydantic import BaseModel
from uuid import uuid4


class Parameter(IParameter, BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    description: str
    required: bool = False
    enum: list[str] | None = None
    items: dict[str, object] | None = None
    input_type: str | list[str]
    type: str = "Parameter"

    def __eq__(
        self, other: object
    ) -> bool:  # pragma: no cover - simple equality
        if not isinstance(other, Parameter):
            return False
        self_dict = self.model_dump()
        other_dict = other.model_dump()
        self_dict.pop("id", None)
        other_dict.pop("id", None)
        return self_dict == other_dict

    def get_name(self) -> str:
        return self.name
