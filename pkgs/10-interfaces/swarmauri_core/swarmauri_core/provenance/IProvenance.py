"""Contracts for artifact provenance providers."""

from abc import ABC, abstractmethod
from typing import Any, Mapping
from swarmauri_core.crypto import ICryptoKeyRef
from .types import (
    Artifact,
    ProvenanceManifest,
    ProvenanceCapabilities,
    SignedArtifact,
    VerificationPolicy,
    VerificationResult,
)


class IProvenance(ABC):
    @abstractmethod
    def supports(self) -> ProvenanceCapabilities:
        pass

    @abstractmethod
    async def create(
        self, artifact: Artifact, claims: Mapping[str, Any]
    ) -> ProvenanceManifest:
        pass

    @abstractmethod
    async def sign(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: ICryptoKeyRef
    ) -> SignedArtifact:
        pass

    @abstractmethod
    async def inspect(
        self, artifact: Artifact, *, evidence: bytes | None = None
    ) -> ProvenanceManifest:
        pass

    @abstractmethod
    async def verify(
        self,
        artifact: Artifact,
        *,
        evidence: bytes | None = None,
        policy: VerificationPolicy | None = None,
    ) -> VerificationResult:
        pass
