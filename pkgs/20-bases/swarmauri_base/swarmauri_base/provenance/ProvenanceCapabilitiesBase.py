from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.provenance.types import IProvenanceCapabilities


@ComponentBase.register_model()
class ProvenanceCapabilitiesBase(IProvenanceCapabilities, ComponentBase):
    """Validated immutable ProvenanceCapabilities value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ProvenanceCapabilitiesBase"] = "ProvenanceCapabilitiesBase"
    resource: Literal["ProvenanceCapabilities"] = (
        ResourceTypes.PROVENANCE_CAPABILITIES.value
    )
    format: str
    embedded: bool
    media_types: tuple[str, ...] = ("*/*",)

    def __init__(self, *args, **data):
        bind_fields(IProvenanceCapabilities, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(IProvenanceCapabilities)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IProvenanceCapabilities, self
        ) == identity(IProvenanceCapabilities, other)

    def __hash__(self):
        return hash(identity(IProvenanceCapabilities, self))
