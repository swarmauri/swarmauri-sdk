"""Provider-neutral artifact inputs and verification outcomes."""

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


@dataclass(frozen=True)
class Artifact:
    content: bytes = field(repr=False)
    media_type: str
    name: str
    provider: str | None = None
    model: str | None = None


@dataclass(frozen=True)
class ProvenanceManifest:
    """Inspection is unauthenticated. Use verify before acting on claims."""

    format: str
    data: dict[str, Any]


@dataclass(frozen=True)
class SignedArtifact:
    artifact: Artifact
    evidence: bytes | None = None


@dataclass(frozen=True)
class ProvenanceCapabilities:
    format: str
    embedded: bool
    media_types: tuple[str, ...] = ("*/*",)


@dataclass(frozen=True)
class VerificationPolicy:
    """Raw Ed25519 keys for sidecars or PEM trust anchors for C2PA."""

    trusted_keys: tuple[bytes, ...] = ()
    candidate_keys: tuple[bytes, ...] = ()
    trust_anchors: str = ""


class Status(StrEnum):
    ABSENT = "absent"
    INVALID = "invalid"
    VALID_UNTRUSTED = "valid_untrusted"
    TRUSTED = "trusted"
    INDETERMINATE = "indeterminate"
    UNSUPPORTED = "unsupported"


@dataclass(frozen=True)
class VerificationResult:
    status: Status
    findings: tuple[str, ...] = ()

    @property
    def trusted(self) -> bool:
        return self.status is Status.TRUSTED
