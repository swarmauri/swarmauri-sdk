"""Common verification policy for detached, externally keyed evidence."""

from swarmauri_base._record_factory import record_factory
from swarmauri_base.provenance.ProvenanceManifestBase import (
    ProvenanceManifestBase,
)
from swarmauri_base.provenance.VerificationResultBase import (
    VerificationResultBase,
)
from swarmauri_base.provenance.VerificationPolicyBase import (
    VerificationPolicyBase,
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
        return record_factory(
            ProvenanceManifestBase, "swarmauri.provenance_manifests"
        )(self.supports().format, self.unpack(evidence)[0])

    async def verify(
        self,
        artifact: IArtifact,
        *,
        evidence: bytes | None = None,
        policy: IVerificationPolicy | None = None,
    ) -> IVerificationResult:
        if evidence is None:
            return record_factory(
                VerificationResultBase, "swarmauri.verification_results"
            )(Status.ABSENT)
        policy = (
            policy
            or record_factory(
                VerificationPolicyBase, "swarmauri.verification_policies"
            )()
        )
        try:
            data, proof = self.unpack(evidence)
            if not self.matches(artifact, data):
                return record_factory(
                    VerificationResultBase, "swarmauri.verification_results"
                )(Status.INVALID, ("subject mismatch",))
            keys = policy.trusted_keys + policy.candidate_keys
            if not keys:
                return record_factory(
                    VerificationResultBase, "swarmauri.verification_results"
                )(Status.INDETERMINATE, ("no verification key",))
            for key in keys:
                if await self.authenticate(data, proof, key):
                    return record_factory(
                        VerificationResultBase,
                        "swarmauri.verification_results",
                    )(
                        Status.TRUSTED
                        if key in policy.trusted_keys
                        else Status.VALID_UNTRUSTED
                    )
            return record_factory(
                VerificationResultBase, "swarmauri.verification_results"
            )(Status.INVALID, ("signature mismatch",))
        except (
            ValueError,
            TypeError,
            KeyError,
            IndexError,
            RecursionError,
            AttributeError,
        ):
            return record_factory(
                VerificationResultBase, "swarmauri.verification_results"
            )(Status.INVALID, ("malformed evidence",))
