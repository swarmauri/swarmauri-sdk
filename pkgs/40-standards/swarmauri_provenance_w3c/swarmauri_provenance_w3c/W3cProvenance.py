"""A constrained W3C PROV-O JSON-LD graph inside a signed sidecar."""

from typing import Any, Literal, Mapping
from swarmauri_standard.records.provenance import (
    Artifact,
    ProvenanceManifest,
    ProvenanceCapabilities,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance import ProvenanceBase

from hashlib import sha256
from pydantic import AnyUrl, TypeAdapter, field_validator
from swarmauri_provenance_jws import JwsProvenance

PROV = "http://www.w3.org/ns/prov#"


@ComponentBase.register_type(ProvenanceBase, "W3cProvenance")
class W3cProvenance(JwsProvenance):
    """Bind a generated entity to an activity, its agent and optional input."""

    type: Literal["W3cProvenance"] = "W3cProvenance"
    activity: str
    agent: str
    source: str | None = None

    @field_validator("activity", "agent", "source")
    @classmethod
    def absolute_iri(cls, value: str | None) -> str | None:
        if value is not None:
            TypeAdapter(AnyUrl).validate_python(value)
        return value

    def supports(self) -> ProvenanceCapabilities:
        return ProvenanceCapabilities("prov-o+jws", False)

    def graph(self, artifact: Artifact, claims: Mapping[str, Any]) -> dict:
        entity = {
            "@id": "urn:sha256:" + sha256(artifact.content).hexdigest(),
            "@type": PROV + "Entity",
            PROV + "wasGeneratedBy": {"@id": self.activity},
            PROV + "wasAttributedTo": {"@id": self.agent},
            PROV + "value": {"@type": "@json", "@value": dict(claims)},
        }
        activity = {
            "@id": self.activity,
            "@type": PROV + "Activity",
            PROV + "wasAssociatedWith": {"@id": self.agent},
        }
        nodes = [
            entity,
            activity,
            {"@id": self.agent, "@type": PROV + "Agent"},
        ]
        if self.source:
            entity[PROV + "wasDerivedFrom"] = {"@id": self.source}
            activity[PROV + "used"] = {"@id": self.source}
            nodes.append({"@id": self.source, "@type": PROV + "Entity"})
        return {"@graph": nodes}

    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        sidecar = await super().create(artifact, self.graph(artifact, claims))
        return ProvenanceManifest(self.supports().format, sidecar.data)

    def matches(self, artifact: Artifact, data: dict) -> bool:
        if not super().matches(artifact, data):
            return False
        graph = data["metadata"]
        claims = graph["@graph"][0][PROV + "value"]["@value"]
        return isinstance(claims, dict) and graph == self.graph(
            artifact, claims
        )
