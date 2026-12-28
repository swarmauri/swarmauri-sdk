"""Contracts for artifact provenance providers."""

from abc import ABC, abstractmethod
from typing import Any, Mapping
from swarmauri_core.crypto import ICryptoKeyRef
from .types import (
    IArtifact,
    IProvenanceManifest,
    IProvenanceCapabilities,
    ISignedArtifact,
    IVerificationPolicy,
    IVerificationResult,
)


class IProvenance(ABC):
    @abstractmethod
    def supports(self) -> IProvenanceCapabilities:
        pass

    @abstractmethod
    async def create(
        self, artifact: IArtifact, claims: Mapping[str, Any]
    ) -> IProvenanceManifest:
        pass

    @abstractmethod
    async def sign(
        self,
        artifact: IArtifact,
        manifest: IProvenanceManifest,
        key: ICryptoKeyRef,
    ) -> ISignedArtifact:
        pass

    @abstractmethod
    async def inspect(
        self, artifact: IArtifact, *, evidence: bytes | None = None
    ) -> IProvenanceManifest:
        pass

    @abstractmethod
    async def verify(
        self,
        artifact: IArtifact,
        *,
        evidence: bytes | None = None,
        policy: IVerificationPolicy | None = None,
    ) -> IVerificationResult:
        pass
