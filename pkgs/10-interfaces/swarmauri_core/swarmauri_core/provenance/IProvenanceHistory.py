from abc import ABC, abstractmethod
from swarmauri_core.crypto import ICryptoKeyRef
from .types import Artifact, ProvenanceManifest, SignedArtifact


class IProvenanceHistory(ABC):
    """Derivatives and their unverified manifest history."""

    @abstractmethod
    async def derive(
        self,
        parent: Artifact,
        artifact: Artifact,
        manifest: ProvenanceManifest,
        key: ICryptoKeyRef,
    ) -> SignedArtifact:
        pass

    @abstractmethod
    async def history(
        self, artifact: Artifact
    ) -> tuple[ProvenanceManifest, ...]:
        pass
