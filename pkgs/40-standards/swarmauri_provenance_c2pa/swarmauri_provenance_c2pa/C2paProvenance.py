"""C2PA manifests with explicit, per-operation trust settings."""

import asyncio
from dataclasses import replace
from io import BytesIO
from typing import Any, Literal, Mapping
import c2pa
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance import ProvenanceBase
from swarmauri_core.crypto.types import KeyRef, KeyType
from swarmauri_core.provenance import (
    Artifact,
    IEmbeddedProvenance,
    IProvenanceHistory,
    ProvenanceManifest,
    ProvenanceCapabilities,
    SignedArtifact,
    VerificationPolicy,
    VerificationResult,
    Status,
)


def _settings(anchors: str = "") -> c2pa.Settings:
    config = {
        "verify": {
            "verify_trust": True,
            "remote_manifest_fetch": False,
            "ocsp_fetch": False,
        }
    }
    if anchors:
        config["trust"] = {"trust_anchors": anchors}
    return c2pa.Settings.from_dict(config)


@ComponentBase.register_type(ProvenanceBase, "C2paProvenance")
class C2paProvenance(ProvenanceBase, IEmbeddedProvenance, IProvenanceHistory):
    """Embed ES256 credentials or inspect media without a key."""

    type: Literal["C2paProvenance"] = "C2paProvenance"
    certificate_chain: bytes = b""
    source_type: str | None = None
    timestamp_url: str | None = None

    def supports(self) -> ProvenanceCapabilities:
        return ProvenanceCapabilities(
            "c2pa",
            True,
            tuple(
                sorted(
                    t
                    for t in c2pa.Builder.get_supported_mime_types()
                    if "/" in t
                )
            ),
        )

    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        return ProvenanceManifest(
            "c2pa",
            {
                "title": artifact.name,
                "claim_generator_info": [{"name": "Swarmauri"}],
                "assertions": [
                    {"label": "com.swarmauri.provenance", "data": dict(claims)}
                ],
            },
        )

    async def sign(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: KeyRef
    ) -> SignedArtifact:
        return SignedArtifact(await self.embed(artifact, manifest, key))

    async def embed(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: KeyRef
    ) -> Artifact:
        parent = None if self.source_type else artifact
        return await self._signed_media(artifact, manifest, key, parent)

    async def derive(
        self,
        parent: Artifact,
        artifact: Artifact,
        manifest: ProvenanceManifest,
        key: KeyRef,
    ) -> SignedArtifact:
        return SignedArtifact(
            await self._signed_media(artifact, manifest, key, parent)
        )

    async def extract(self, artifact: Artifact) -> ProvenanceManifest:
        store = await self.inspect(artifact)
        return ProvenanceManifest(
            "c2pa", store.data["manifests"][store.data["active_manifest"]]
        )

    async def history(
        self, artifact: Artifact
    ) -> tuple[ProvenanceManifest, ...]:
        store = await self.inspect(artifact)
        return tuple(
            ProvenanceManifest("c2pa", data)
            for data in store.data["manifests"].values()
        )

    async def _signed_media(
        self,
        artifact: Artifact,
        manifest: ProvenanceManifest,
        key: KeyRef,
        parent: Artifact | None,
    ) -> Artifact:
        material = self.signing_material(manifest, key)
        if key.type != KeyType.EC or not self.certificate_chain:
            raise ValueError(
                "ES256 requires a PEM EC key and certificate chain"
            )
        return await asyncio.to_thread(
            self._embed, artifact, manifest, material, parent
        )

    def _embed(
        self,
        artifact: Artifact,
        manifest: ProvenanceManifest,
        material: bytes,
        parent: Artifact | None,
    ) -> Artifact:
        info = c2pa.C2paSignerInfo(
            b"es256",
            self.certificate_chain,
            material,
            self.timestamp_url.encode() if self.timestamp_url else None,
        )
        dest = BytesIO()
        with (
            _settings() as settings,
            c2pa.Context(settings) as context,
            c2pa.Signer.from_info(info) as signer,
            c2pa.Builder(manifest.data, context=context) as builder,
        ):
            if parent is None:
                try:
                    with c2pa.Reader(
                        artifact.media_type,
                        BytesIO(artifact.content),
                        context=context,
                    ):
                        raise ValueError(
                            "Use edit mode to preserve existing credentials"
                        )
                except c2pa.C2paError.ManifestNotFound:
                    pass
                builder.set_intent(
                    c2pa.C2paBuilderIntent.CREATE,
                    c2pa.C2paDigitalSourceType[self.source_type],
                )
            else:
                builder.set_intent(c2pa.C2paBuilderIntent.EDIT)
                builder.add_ingredient(
                    {"relationship": "parentOf", "title": parent.name},
                    parent.media_type,
                    BytesIO(parent.content),
                )
            builder.sign(
                signer, artifact.media_type, BytesIO(artifact.content), dest
            )
        return replace(artifact, content=dest.getvalue())

    def _read(
        self, artifact: Artifact, anchors: str
    ) -> tuple[dict, str | None, dict]:
        with (
            _settings(anchors) as settings,
            c2pa.Context(settings) as context,
            c2pa.Reader(
                artifact.media_type, BytesIO(artifact.content), context=context
            ) as reader,
        ):
            return (
                self.decode(reader.json().encode()),
                reader.get_validation_state(),
                reader.get_validation_results() or {},
            )

    async def inspect(
        self, artifact: Artifact, *, evidence: bytes | None = None
    ) -> ProvenanceManifest:
        if evidence is not None:
            raise ValueError("Expected embedded credentials")
        store, _, _ = await asyncio.to_thread(self._read, artifact, "")
        return ProvenanceManifest("c2pa", store)

    async def verify(
        self,
        artifact: Artifact,
        *,
        evidence: bytes | None = None,
        policy: VerificationPolicy | None = None,
    ) -> VerificationResult:
        if (
            evidence is not None
            or artifact.media_type not in self.supports().media_types
        ):
            return VerificationResult(Status.UNSUPPORTED)
        anchors = policy.trust_anchors if policy else ""
        try:
            _, state, results = await asyncio.to_thread(
                self._read, artifact, anchors
            )
        except c2pa.C2paError.ManifestNotFound:
            return VerificationResult(Status.ABSENT)
        except c2pa.C2paError.NotSupported:
            return VerificationResult(Status.UNSUPPORTED)
        except c2pa.C2paError.RemoteManifest:
            return VerificationResult(
                Status.INDETERMINATE, ("remote manifest",)
            )
        except (c2pa.C2paError, ValueError) as exc:
            return VerificationResult(Status.INVALID, (type(exc).__name__,))
        failures = tuple(
            f["code"]
            for f in results.get("activeManifest", {}).get("failure", [])
        )
        status = {
            "Trusted": Status.TRUSTED if anchors else Status.VALID_UNTRUSTED,
            "Valid": Status.VALID_UNTRUSTED,
            "Invalid": Status.INVALID,
        }.get(state, Status.INDETERMINATE)
        return VerificationResult(status, failures)
