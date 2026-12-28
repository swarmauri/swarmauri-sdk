"""Reference the origin and reliability of an observation."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.evaluator_results import IEvidence
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class EvidenceBase(IEvidence, ComponentBase):
    """Reference the origin and reliability of an observation."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["EvidenceBase"] = "EvidenceBase"
    resource: Literal["Evidence"] = ResourceTypes.EVIDENCE.value
    location: str
    revision: str
    method: str
    level: Literal["observed", "claimed", "unavailable", "verified"]
    digest: str = ""
    timestamp: str = ""

    def __init__(self, *args, **data):
        bind_fields(IEvidence, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "location": self.location,
            "revision": self.revision,
            "method": self.method,
            "level": self.level,
            "digest": self.digest,
            "timestamp": self.timestamp,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IEvidence, self
        ) == identity(IEvidence, other)

    def __hash__(self):
        return hash(identity(IEvidence, self))
