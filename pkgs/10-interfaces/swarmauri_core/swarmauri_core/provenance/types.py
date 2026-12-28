"""Provider-neutral artifact inputs and verification outcomes."""

from abc import ABC, abstractmethod
from typing import Literal


from typing import Any


class IArtifact(ABC):
    content: bytes
    media_type: str
    name: str
    provider: str | None
    model: str | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IProvenanceManifest(ABC):
    format: str
    data: dict[str, Any]

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class ISignedArtifact(ABC):
    artifact: IArtifact
    evidence: bytes | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IProvenanceCapabilities(ABC):
    format: str
    embedded: bool
    media_types: tuple[str, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IVerificationPolicy(ABC):
    trusted_keys: tuple[bytes, ...]
    candidate_keys: tuple[bytes, ...]
    trust_anchors: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


IStatus = Literal[
    "absent",
    "invalid",
    "valid_untrusted",
    "trusted",
    "indeterminate",
    "unsupported",
]


class IVerificationResult(ABC):
    status: IStatus
    findings: tuple[str, ...]

    @property
    @abstractmethod
    def trusted(self) -> bool: ...

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...
