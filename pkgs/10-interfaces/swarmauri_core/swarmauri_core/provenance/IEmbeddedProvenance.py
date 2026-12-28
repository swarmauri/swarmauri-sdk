from abc import ABC, abstractmethod
from swarmauri_core.crypto import ICryptoKeyRef
from .types import IArtifact, IProvenanceManifest


class IEmbeddedProvenance(ABC):
    """Media formats that carry their own signed provenance."""

    @abstractmethod
    async def embed(
        self,
        artifact: IArtifact,
        manifest: IProvenanceManifest,
        key: ICryptoKeyRef,
    ) -> IArtifact:
        pass

    @abstractmethod
    async def extract(self, artifact: IArtifact) -> IProvenanceManifest:
        pass
