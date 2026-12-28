"""Optional lifecycle for issuers accepting externally signed requests."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum


class EnrollmentStatus(str, Enum):
    PENDING = "pending"
    ISSUED = "issued"
    DENIED = "denied"
    FAILED = "failed"


@dataclass(frozen=True, slots=True)
class CertificateOrder:
    """Opaque order reference and leaf-first DER certificates, if issued."""

    order_id: str
    status: EnrollmentStatus
    chain: tuple[bytes, ...] = ()
    retry_after: int | None = None

    def __post_init__(self) -> None:
        if not self.order_id or not isinstance(self.status, EnrollmentStatus):
            raise ValueError("Invalid order identity or state")
        if (self.status is EnrollmentStatus.ISSUED) != bool(self.chain):
            raise ValueError("Only issued orders carry a chain")
        if not isinstance(self.chain, tuple) or any(
            not isinstance(c, bytes) or not c for c in self.chain
        ):
            raise ValueError("Expected a tuple of nonempty certificate bytes")
        if self.retry_after is not None and (
            self.status is not EnrollmentStatus.PENDING
            or type(self.retry_after) is not int
            or self.retry_after < 0
        ):
            raise ValueError("Invalid retry interval in seconds")


class ICertificateEnrollment(ABC):
    """Only invoke operations advertised by supports()['features']."""

    @abstractmethod
    async def submit_csr(self, csr: bytes) -> CertificateOrder:
        pass

    @abstractmethod
    async def get_order(self, order_id: str) -> CertificateOrder:
        pass

    @abstractmethod
    async def retrieve_certificate(self, order_id: str) -> tuple[bytes, ...]:
        pass

    @abstractmethod
    async def renew_certificate(self, csr: bytes) -> CertificateOrder:
        pass

    @abstractmethod
    async def revoke_certificate(self, order_id: str, *, reason: str) -> None:
        pass
