"""C2PA manifests with explicit, per-operation trust settings."""

import asyncio
from collections.abc import Callable
from datetime import datetime, timezone
from io import BytesIO
from typing import Any, Literal, Mapping

import c2pa
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from pydantic import Field, InstanceOf
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance import ProvenanceBase
from swarmauri_cryptorecords_default import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse
from swarmauri_provenancerecords_default import (
    Artifact,
    ProvenanceCapabilities,
    ProvenanceManifest,
    SignedArtifact,
    VerificationPolicy,
    VerificationResult,
)
from swarmauri_core.provenance import IEmbeddedProvenance, IProvenanceHistory
from swarmauri_base.provenance.enums import Status
from swarmauri_core.signing import ISigning

from .trust import C2paVerificationPolicy


def _settings(anchors: str = "", tsa: str = "") -> c2pa.Settings:
    config = {
        "verify": {
            "verify_trust": True,
            "remote_manifest_fetch": False,
            "ocsp_fetch": False,
        }
    }
    if tsa:
        config["trust"] = {
            "anchors": [
                {"trust_kind": "manifest", "trust_anchors": anchors},
                {"trust_kind": "tsa", "trust_anchors": tsa},
            ]
        }
        config["verify"]["verify_timestamp_trust"] = True
    elif anchors:
        config["trust"] = {"trust_anchors": anchors}
    return c2pa.Settings.from_dict(config)


@ComponentBase.register_type(ProvenanceBase, "C2paProvenance")
class C2paProvenance(ProvenanceBase, IEmbeddedProvenance, IProvenanceHistory):
    """Embed ES256 credentials or inspect media without a key."""

    type: Literal["C2paProvenance"] = "C2paProvenance"
    certificate_chain: bytes = b""
    source_type: str | None = None
    timestamp_url: str | None = None

    signer: InstanceOf[ISigning] | None = Field(
        default=None, exclude=True, repr=False
    )
    signing_timeout: float = Field(default=30, gt=0, allow_inf_nan=False)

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
        if key.key_type != KeyType.EC or not self.certificate_chain:
            raise ValueError("ES256 requires an EC key and certificate chain")
        if self.signer is None:
            material = self.signing_material(manifest, key)

            def factory():
                return c2pa.Signer.from_info(
                    c2pa.C2paSignerInfo(
                        b"es256",
                        self.certificate_chain,
                        material,
                        self.timestamp_url.encode()
                        if self.timestamp_url
                        else None,
                    )
                )
        else:
            if (
                manifest.format != "c2pa"
                or KeyUse.SIGN not in key.uses
                or key.material is not None
            ):
                raise ValueError(
                    "Expected C2PA, SIGN usage and no local key material"
                )
            factory = self._remote_factory(key, self.signer)
        return await asyncio.to_thread(
            self._embed, artifact, manifest, factory, parent
        )

    def _remote_factory(
        self, key: KeyRef, signer: ISigning
    ) -> Callable[[], c2pa.Signer]:
        chain = self.certificate_chain.decode("ascii")
        public = x509.load_pem_x509_certificate(
            self.certificate_chain
        ).public_key()
        if not isinstance(public, ec.EllipticCurvePublicKey) or not isinstance(
            public.curve, ec.SECP256R1
        ):
            raise ValueError("Expected a P-256 signing certificate")
        loop = asyncio.get_running_loop()

        def callback(payload: bytes) -> bytes:
            # Keep the signer on its original event loop.
            pending = asyncio.run_coroutine_threadsafe(
                signer.sign_bytes(key, payload, alg="ES256"), loop
            )
            try:
                signatures = pending.result(timeout=self.signing_timeout)
            except TimeoutError:
                pending.cancel()
                raise
            if len(signatures) != 1 or signatures[0]["alg"] not in (
                "ES256",
                "ECDSA-P256-SHA256",
            ):
                raise ValueError("Expected exactly one ES256 signature")
            signature = signatures[0]["sig"]
            if not isinstance(signature, bytes):
                raise ValueError("Expected a DER signature")
            public.verify(signature, payload, ec.ECDSA(hashes.SHA256()))
            return signature

        return lambda: c2pa.Signer.from_callback(
            callback, c2pa.C2paSigningAlg.ES256, chain, self.timestamp_url
        )

    def _embed(
        self,
        artifact: Artifact,
        manifest: ProvenanceManifest,
        factory: Callable[[], c2pa.Signer],
        parent: Artifact | None,
    ) -> Artifact:
        dest = BytesIO()
        with (
            _settings() as settings,
            c2pa.Context(settings) as context,
            factory() as signer,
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
        return artifact.revised(content=dest.getvalue())

    def _read(
        self, artifact: Artifact, anchors: str, tsa: str = ""
    ) -> tuple[dict, str | None, dict]:
        with (
            _settings(anchors, tsa) as settings,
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
        tsa = ""
        if isinstance(policy, C2paVerificationPolicy):
            if datetime.now(timezone.utc) >= policy.expires:
                return VerificationResult(
                    Status.INDETERMINATE, ("expired trust list",)
                )
            tsa = policy.tsa_anchors
        try:
            _, state, results = await asyncio.to_thread(
                self._read, artifact, anchors, tsa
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
