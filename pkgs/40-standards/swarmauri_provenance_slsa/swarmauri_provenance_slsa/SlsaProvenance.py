"""SLSA v1 build predicate over the SDK in-toto profile."""

from typing import Any, Literal, Mapping
from swarmauri_standard.records.provenance import (
    Artifact,
    ProvenanceManifest,
    ProvenanceCapabilities,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance import ProvenanceBase

from pydantic import AnyUrl, TypeAdapter, field_validator
from swarmauri_provenance_intoto import InTotoProvenance

PREDICATE = "https://slsa.dev/provenance/v1"


@ComponentBase.register_type(ProvenanceBase, "SlsaProvenance")
class SlsaProvenance(InTotoProvenance):
    """Pin builder identity and build type independently of the envelope."""

    type: Literal["SlsaProvenance"] = "SlsaProvenance"
    predicate_type: Literal["https://slsa.dev/provenance/v1"] = PREDICATE
    builder_id: str
    build_type: str
    expected_parameters: dict[str, Any] | None = None

    @field_validator("builder_id", "build_type")
    @classmethod
    def absolute_uri(cls, value: str) -> str:
        TypeAdapter(AnyUrl).validate_python(value)
        return value

    def supports(self) -> ProvenanceCapabilities:
        return ProvenanceCapabilities("slsa", False)

    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        """Treat claims as the build's external parameters."""
        statement = await super().create(
            artifact,
            {
                "buildDefinition": {
                    "buildType": self.build_type,
                    "externalParameters": dict(claims),
                },
                "runDetails": {"builder": {"id": self.builder_id}},
            },
        )
        return ProvenanceManifest("slsa", statement.data)

    def matches(self, artifact: Artifact, data: dict) -> bool:
        if not super().matches(artifact, data):
            return False
        predicate = data["predicate"]
        definition = predicate["buildDefinition"]
        parameters = definition["externalParameters"]
        return (
            definition["buildType"] == self.build_type
            and predicate["runDetails"]["builder"]["id"] == self.builder_id
            and isinstance(parameters, dict)
            and (
                self.expected_parameters is None
                or self.encode(parameters)
                == self.encode(self.expected_parameters)
            )
        )
