"""Checked leaf-first enrollment response."""

from dataclasses import dataclass
from swarmauri_base.certs import EnrollmentStatus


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
