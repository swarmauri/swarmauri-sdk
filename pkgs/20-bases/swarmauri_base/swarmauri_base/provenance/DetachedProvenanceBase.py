"""Common verification policy for detached, externally keyed evidence."""

from swarmauri_base.provenance.ProvenanceManifest import (
    ProvenanceManifest,
)
from swarmauri_base.provenance.VerificationResult import (
    VerificationResult,
)
from swarmauri_base.provenance.VerificationPolicy import (
    VerificationPolicy,
)
from swarmauri_base.ComponentBase import ComponentBase
from abc import abstractmethod
from swarmauri_core.provenance import (
    IArtifact,
    IProvenanceManifest,
    IVerificationResult,
    IVerificationPolicy,
)
from swarmauri_base.provenance.enums import Status
from .ProvenanceBase import ProvenanceBase


@ComponentBase.register_model()
class DetachedProvenanceBase(ProvenanceBase):
    @abstractmethod
    def unpack(self, evidence: bytes) -> tuple[dict, bytes]:
        pass

    @abstractmethod
    def matches(self, artifact: IArtifact, data: dict) -> bool:
        pass

    @abstractmethod
    async def authenticate(
        self, data: dict, proof: bytes, public_key: bytes
    ) -> bool:
        pass

    async def inspect(
        self, artifact: IArtifact, *, evidence: bytes | None = None
    ) -> IProvenanceManifest:
        if evidence is None:
            raise ValueError("Detached evidence required")
        return ProvenanceManifest(
            self.supports().format, self.unpack(evidence)[0]
        )

    async def verify(
        self,
        artifact: IArtifact,
        *,
        evidence: bytes | None = None,
        policy: IVerificationPolicy | None = None,
    ) -> IVerificationResult:
        if evidence is None:
            return VerificationResult(Status.ABSENT)
        policy = policy or VerificationPolicy()
        try:
            data, proof = self.unpack(evidence)
            if not self.matches(artifact, data):
                return VerificationResult(
                    Status.INVALID, ("subject mismatch",)
                )
            keys = policy.trusted_keys + policy.candidate_keys
            if not keys:
                return VerificationResult(
                    Status.INDETERMINATE, ("no verification key",)
                )
            for key in keys:
                if await self.authenticate(data, proof, key):
                    return VerificationResult(
                        Status.TRUSTED
                        if key in policy.trusted_keys
                        else Status.VALID_UNTRUSTED
                    )
            return VerificationResult(Status.INVALID, ("signature mismatch",))
        except (
            ValueError,
            TypeError,
            KeyError,
            IndexError,
            RecursionError,
            AttributeError,
        ):
            return VerificationResult(Status.INVALID, ("malformed evidence",))
