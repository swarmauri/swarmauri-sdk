from abc import ABC, abstractmethod
from swarmauri_core.crypto import ICryptoKeyRef
from .types import IArtifact, IProvenanceManifest, ISignedArtifact


class IProvenanceHistory(ABC):
    """Derivatives and their unverified manifest history."""

    @abstractmethod
    async def derive(
        self,
        parent: IArtifact,
        artifact: IArtifact,
        manifest: IProvenanceManifest,
        key: ICryptoKeyRef,
    ) -> ISignedArtifact:
        pass

    @abstractmethod
    async def history(
        self, artifact: IArtifact
    ) -> tuple[IProvenanceManifest, ...]:
        pass
