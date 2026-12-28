"""Identify a subject at a specific revision."""

from typing import Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.evaluator_results import ISubjectRef
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class SubjectRefBase(ISubjectRef, ComponentBase):
    """Identify a subject at a specific revision."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["SubjectRefBase"] = "SubjectRefBase"
    resource: Literal["SubjectRef"] = ResourceTypes.SUBJECT_REF.value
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
