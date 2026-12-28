"""Identify a subject at a specific revision."""

from typing import Self

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.evaluator_results import ISubjectRef

from swarmauri_values._record_fields import bind_fields, identity


class SubjectRef(ISubjectRef, BaseModel):
    """Identify a subject at a specific revision."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    kind: str
    id: str = Field(...)
    revision: str

    def __init__(self, *args, **data):
        bind_fields(ISubjectRef, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "kind": self.kind,
            "id": self.id,
            "revision": self.revision,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ISubjectRef, self
        ) == identity(ISubjectRef, other)

    def __hash__(self):
        return hash(identity(ISubjectRef, self))
