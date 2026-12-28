from abc import ABC, abstractmethod
from swarmauri_core.crypto import ICryptoKeyRef
from .types import Artifact, ProvenanceManifest


class IEmbeddedProvenance(ABC):
    """Media formats that carry their own signed provenance."""

    @abstractmethod
    async def embed(
        self, artifact: Artifact, manifest: ProvenanceManifest, key: ICryptoKeyRef
    ) -> Artifact:
        pass

    @abstractmethod
    async def extract(self, artifact: Artifact) -> ProvenanceManifest:
        pass
