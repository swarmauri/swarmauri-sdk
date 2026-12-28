from hashlib import sha256
from typing import Any, Literal, Mapping
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance import ProvenanceBase
from swarmauri_base.provenance.DetachedProvenanceBase import (
    DetachedProvenanceBase,
)
from swarmauri_cryptorecords_default import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType
from swarmauri_provenancerecords_default import (
    Artifact,
    ProvenanceManifest,
    ProvenanceCapabilities,
    SignedArtifact,
)
from base64 import b64decode, b64encode
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

STATEMENT = "https://in-toto.io/Statement/v1"
PAYLOAD = "application/vnd.in-toto+json"
PREDICATE = "https://swarmauri.com/provenance/v1"


def _pae(payload: bytes) -> bytes:
    """DSSE v1 pre-authentication encoding for this fixed payload type."""
    media_type = PAYLOAD.encode("ascii")
    return b" ".join(
        (
            b"DSSEv1",
            str(len(media_type)).encode("ascii"),
            media_type,
            str(len(payload)).encode("ascii"),
            payload,
        )
    )


@ComponentBase.register_type(ProvenanceBase, "InTotoProvenance")
class InTotoProvenance(DetachedProvenanceBase):
    """Single-subject in-toto v1 statements with a single DSSE signature."""

    type: Literal["InTotoProvenance"] = "InTotoProvenance"
    predicate_type: str = PREDICATE

    def supports(self) -> ProvenanceCapabilities:
        return ProvenanceCapabilities("in-toto", False)

    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        return ProvenanceManifest(
            "in-toto",
            {
                "_type": STATEMENT,
                "subject": [
                    {
                        "name": artifact.name,
                        "digest": {
                            "sha256": sha256(artifact.content).hexdigest()
                        },
                    }
                ],
                "predicateType": self.predicate_type,
                "predicate": dict(claims),
            },
        )

    def matches(self, artifact: Artifact, data: dict) -> bool:
        subjects = data["subject"]
        return (
            data["_type"] == STATEMENT
            and data["predicateType"] == self.predicate_type
            and isinstance(data["predicate"], dict)
            and isinstance(subjects, list)
            and len(subjects) == 1
            and subjects[0]["name"] == artifact.name
            and subjects[0]["digest"]["sha256"]
            == sha256(artifact.content).hexdigest()
        )

    async def sign(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: KeyRef
    ) -> SignedArtifact:
        material = self.signing_material(manifest, key)
        if key.key_type != KeyType.ED25519 or not self.matches(
            artifact, manifest.data
        ):
            raise ValueError("Expected Ed25519 and a matching artifact")
        payload = self.encode(manifest.data)
        signature = Ed25519PrivateKey.from_private_bytes(material).sign(
            _pae(payload)
        )
        return SignedArtifact(
            artifact,
            self.encode(
                {
                    "payloadType": PAYLOAD,
                    "payload": b64encode(payload).decode(),
                    "signatures": [
                        {
                            "keyid": key.kid,
                            "sig": b64encode(signature).decode(),
                        }
                    ],
                }
            ),
        )

    def unpack(self, evidence: bytes) -> tuple[dict, bytes]:
        record = self.decode(evidence)
        signatures = record["signatures"]
        if (
            record["payloadType"] != PAYLOAD
            or not isinstance(signatures, list)
            or len(signatures) != 1
        ):
            raise ValueError("Expected a single signed in-toto statement")
        payload = b64decode(record["payload"], validate=True)
        signature = b64decode(signatures[0]["sig"], validate=True)
        if len(signature) != 64:
            raise ValueError("Invalid Ed25519 signature length")
        return self.decode(payload), signature + payload

    async def authenticate(
        self, data: dict, proof: bytes, public_key: bytes
    ) -> bool:
        try:
            Ed25519PublicKey.from_public_bytes(public_key).verify(
                proof[:64], _pae(proof[64:])
            )
            return True
        except InvalidSignature:
            return False
