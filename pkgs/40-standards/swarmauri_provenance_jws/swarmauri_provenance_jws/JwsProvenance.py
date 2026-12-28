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
from swarmauri_signingrecords_default import Signature
from swarmauri_signing_jws import JWSSigner


@ComponentBase.register_type(ProvenanceBase, "JwsProvenance")
class JwsProvenance(DetachedProvenanceBase):
    """Swarmauri image sidecar v1 using Ed25519 compact JWS."""

    type: Literal["JwsProvenance"] = "JwsProvenance"

    def supports(self) -> ProvenanceCapabilities:
        return ProvenanceCapabilities("jws", False)

    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        return ProvenanceManifest(
            "jws",
            {
                "schema_version": 1,
                "artifact_id": artifact.name,
                "media_type": artifact.media_type,
                "byte_count": len(artifact.content),
                "provider": artifact.provider,
                "model": artifact.model,
                "sha256": sha256(artifact.content).hexdigest(),
                "metadata": dict(claims),
            },
        )

    def matches(self, artifact: Artifact, data: dict) -> bool:
        return (
            data["schema_version"] == 1
            and data["artifact_id"] == artifact.name
            and data["media_type"] == artifact.media_type
            and data["byte_count"] == len(artifact.content)
            and data["sha256"] == sha256(artifact.content).hexdigest()
            and isinstance(data["metadata"], dict)
        )

    async def sign(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: KeyRef
    ) -> SignedArtifact:
        material = self.signing_material(manifest, key)
        if key.key_type != KeyType.ED25519 or not self.matches(
            artifact, manifest.data
        ):
            raise ValueError("Expected Ed25519 and a matching artifact")
        signatures = await JWSSigner().sign_envelope(
            {"kind": "raw_ed25519_sk", "bytes": material},
            manifest.data,
            alg="EdDSA",
            canon="json",
            opts={"kid": key.kid},
        )
        return SignedArtifact(
            artifact,
            self.encode(
                {
                    "manifest": manifest.data,
                    "jws": signatures[0].artifact.decode("ascii"),
                }
            ),
        )

    def unpack(self, evidence: bytes) -> tuple[dict, bytes]:
        record = self.decode(evidence)
        return record["manifest"], record["jws"].encode("ascii")

    async def authenticate(
        self, data: dict, proof: bytes, public_key: bytes
    ) -> bool:
        signature = Signature(
            kid=None,
            version=None,
            format="jws-compact",
            mode="attached",
            alg="EdDSA",
            artifact=proof,
            meta={"payload_kind": "envelope"},
        )
        return await JWSSigner().verify_envelope(
            data,
            [signature],
            canon="json",
            require={"algs": ["EdDSA"]},
            opts={"ed_pubkeys": [public_key]},
        )
