"""W3C VC 2.0 profile for SHA-256 subjects secured with compact JOSE."""

from typing import Any, Literal, Mapping
from swarmauri_provenancerecords_default import (
    Artifact,
    ProvenanceManifest,
    ProvenanceCapabilities,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance import ProvenanceBase

from hashlib import sha256
from base64 import urlsafe_b64encode, urlsafe_b64decode
from datetime import datetime, timezone, timedelta
import jwt
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)
from pydantic import AnyUrl, TypeAdapter, field_validator, Field
from swarmauri_cryptorecords_default import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType
from swarmauri_provenancerecords_default import SignedArtifact
from swarmauri_base.provenance.DetachedProvenanceBase import (
    DetachedProvenanceBase,
)

CONTEXT = [
    "https://www.w3.org/ns/credentials/v2",
    {
        "ArtifactCredential": "https://swarmauri.com/provenance#ArtifactCredential",
        "artifactName": "https://swarmauri.com/provenance#artifactName",
        "mediaType": "https://swarmauri.com/provenance#mediaType",
        "claims": {
            "@id": "https://swarmauri.com/provenance#claims",
            "@type": "@json",
        },
    },
]
TYPES = ["VerifiableCredential", "ArtifactCredential"]


def _decode_segment(segment: bytes) -> bytes:
    value = urlsafe_b64decode(segment + b"===")
    if urlsafe_b64encode(value).rstrip(b"=") != segment:
        raise ValueError("Noncanonical JOSE segment")
    return value


@ComponentBase.register_type(ProvenanceBase, "VcProvenance")
class VcProvenance(DetachedProvenanceBase):
    """Require a configured issuer and keys authorized for that issuer."""

    type: Literal["VcProvenance"] = "VcProvenance"
    issuer: str
    lifetime_seconds: int = Field(default=86400, ge=1, le=31536000)

    @field_validator("issuer")
    @classmethod
    def issuer_uri(cls, value: str) -> str:
        TypeAdapter(AnyUrl).validate_python(value)
        return value

    def supports(self) -> ProvenanceCapabilities:
        return ProvenanceCapabilities("vc+jwt", False)

    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        now = datetime.now(timezone.utc).replace(microsecond=0)
        from copy import deepcopy

        return ProvenanceManifest(
            "vc+jwt",
            {
                "@context": deepcopy(CONTEXT),
                "type": TYPES.copy(),
                "issuer": self.issuer,
                "validFrom": now.isoformat(),
                "validUntil": (
                    now + timedelta(seconds=self.lifetime_seconds)
                ).isoformat(),
                "credentialSubject": {
                    "id": "urn:sha256:" + sha256(artifact.content).hexdigest(),
                    "artifactName": artifact.name,
                    "mediaType": artifact.media_type,
                    "claims": dict(claims),
                },
            },
        )

    def matches(self, artifact: Artifact, data: dict) -> bool:
        subject = data["credentialSubject"]
        start = datetime.fromisoformat(data["validFrom"])
        end = datetime.fromisoformat(data["validUntil"])
        return (
            set(data)
            == {
                "@context",
                "type",
                "issuer",
                "validFrom",
                "validUntil",
                "credentialSubject",
            }
            and data["@context"] == CONTEXT
            and data["type"] == TYPES
            and data["issuer"] == self.issuer
            and start <= datetime.now(timezone.utc) < end
            and set(subject) == {"id", "artifactName", "mediaType", "claims"}
            and subject["id"]
            == "urn:sha256:" + sha256(artifact.content).hexdigest()
            and subject["artifactName"] == artifact.name
            and subject["mediaType"] == artifact.media_type
            and isinstance(subject["claims"], dict)
        )

    async def sign(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: KeyRef
    ) -> SignedArtifact:
        material = self.signing_material(manifest, key)
        if key.key_type != KeyType.ED25519 or not self.matches(
            artifact, manifest.data
        ):
            raise ValueError("Expected a current matching VC and Ed25519 key")
        token = jwt.encode(
            manifest.data,
            Ed25519PrivateKey.from_private_bytes(material),
            algorithm="EdDSA",
            headers={"typ": "vc+jwt", "cty": "vc", "kid": key.kid},
        )
        return SignedArtifact(artifact, token.encode("ascii"))

    def unpack(self, evidence: bytes) -> tuple[dict, bytes]:
        header, payload, signature = evidence.split(b".")
        h = self.decode(_decode_segment(header))
        if (
            set(h) != {"typ", "alg", "kid", "cty"}
            or h["typ"] != "vc+jwt"
            or h["alg"] != "EdDSA"
            or h["cty"] != "vc"
            or not isinstance(h["kid"], str)
            or len(_decode_segment(signature)) != 64
        ):
            raise ValueError("Unsupported VC header or signature")
        return self.decode(_decode_segment(payload)), evidence

    async def authenticate(
        self, data: dict, proof: bytes, public_key: bytes
    ) -> bool:
        try:
            return (
                jwt.decode(
                    proof,
                    Ed25519PublicKey.from_public_bytes(public_key),
                    algorithms=["EdDSA"],
                )
                == data
            )
        except jwt.InvalidTokenError:
            return False
