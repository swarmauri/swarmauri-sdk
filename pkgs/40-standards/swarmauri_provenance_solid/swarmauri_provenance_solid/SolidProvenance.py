"""Application-directed Solid storage for detached or embedded evidence."""

from typing import Any, Literal, Mapping
from swarmauri_core.provenance import (
    IArtifact as Artifact,
    IProvenanceManifest as ProvenanceManifest,
    IProvenanceCapabilities as ProvenanceCapabilities,
)
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.provenance import ProvenanceBase

from hashlib import sha256
import re
import httpx
from pydantic import Field, InstanceOf
from swarmauri_core.crypto import ICryptoKeyRef as KeyRef
from swarmauri_core.provenance import IProvenance
from swarmauri_core.provenance import (
    ISignedArtifact as SignedArtifact,
    IVerificationResult as VerificationResult,
    IVerificationPolicy as VerificationPolicy,
)
from swarmauri_provenance_jws import JwsProvenance


@ComponentBase.register_type(ProvenanceBase, "SolidProvenance")
class SolidProvenance(ProvenanceBase):
    """Delegate signing and verification. Only publish and fetch use HTTP."""

    type: Literal["SolidProvenance"] = "SolidProvenance"
    provider: InstanceOf[IProvenance] = Field(
        default_factory=JwsProvenance, exclude=True
    )

    def supports(self) -> ProvenanceCapabilities:
        return self.provider.supports()

    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        return await self.provider.create(artifact, claims)

    async def sign(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: KeyRef
    ) -> SignedArtifact:
        return await self.provider.sign(artifact, manifest, key)

    async def inspect(
        self, artifact: Artifact, *, evidence: bytes | None = None
    ) -> ProvenanceManifest:
        return await self.provider.inspect(artifact, evidence=evidence)

    async def verify(
        self,
        artifact: Artifact,
        *,
        evidence: bytes | None = None,
        policy: VerificationPolicy | None = None,
    ) -> VerificationResult:
        return await self.provider.verify(
            artifact, evidence=evidence, policy=policy
        )

    @staticmethod
    def resource_url(container: str, digest: str) -> httpx.URL:
        url = httpx.URL(container)
        if (
            url.scheme != "https"
            or not url.host
            or url.userinfo
            or url.query
            or url.fragment
            or not url.path.endswith("/")
            or not re.fullmatch("[0-9a-f]{64}", digest)
        ):
            raise ValueError("Expected an HTTPS container and SHA-256 digest")
        return url.join(digest + ".bin")

    async def publish(
        self, client: httpx.AsyncClient, container: str, signed: SignedArtifact
    ) -> str:
        """Create a binary resource. Existing content cannot be overwritten."""
        if self.supports().embedded != (signed.evidence is None):
            raise ValueError("Unexpected evidence placement")
        body = (
            signed.artifact.content
            if signed.evidence is None
            else signed.evidence
        )
        digest = sha256(body).hexdigest()
        response = await client.put(
            self.resource_url(container, digest),
            content=body,
            headers={
                "Content-Type": "application/octet-stream",
                "If-None-Match": "*",
            },
            follow_redirects=False,
        )
        response.raise_for_status()
        if response.status_code not in (200, 201, 204):
            raise ValueError("Storage did not confirm the write")
        return digest

    async def fetch(
        self,
        client: httpx.AsyncClient,
        container: str,
        digest: str,
        *,
        max_bytes: int = 16777216,
    ) -> bytes:
        """Read the exact stored bytes. Verify provenance separately."""
        body = bytearray()
        async with client.stream(
            "GET",
            self.resource_url(container, digest),
            headers={
                "Accept": "application/octet-stream",
                "Accept-Encoding": "identity",
            },
            follow_redirects=False,
        ) as response:
            response.raise_for_status()
            async for chunk in response.aiter_bytes():
                if len(body) + len(chunk) > max_bytes:
                    raise ValueError("Resource exceeds byte limit")
                body.extend(chunk)
        if sha256(body).hexdigest() != digest:
            raise ValueError("Resource digest mismatch")
        return bytes(body)
