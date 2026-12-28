"""TrustAsia C2PA subscriber CSR handoff and certificate collection."""

from typing import Literal
from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding
from pydantic import Field, InstanceOf
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.certs import CertificateEnrollmentBase
from swarmauri_core.certs import ICertificateEnrollment
from swarmauri_certservice_est.order import CertificateOrder
from swarmauri_base.certs import EnrollmentStatus
from swarmauri_certservice_est.enrollment import bind_chain, load_request


@ComponentBase.register_type(CertificateEnrollmentBase, "TrustAsiaCertService")
class TrustAsiaCertService(CertificateEnrollmentBase):
    """Use the approved subscriber channel or import an out-of-band result."""

    type: Literal["TrustAsiaCertService"] = "TrustAsiaCertService"
    gateway: InstanceOf[ICertificateEnrollment] | None = Field(
        None, exclude=True, repr=False, frozen=True
    )
    request_der: bytes = Field(exclude=True, repr=False, frozen=True)

    def supports(self):
        features = ("prepare_csr", "import_certificate")
        if self.gateway is not None:
            features += ("submit_csr", "get_order", "retrieve_certificate")
        return {"features": features}

    def prepare_csr(self) -> bytes:
        """Return the signed PEM for the TrustAsia application."""
        return load_request(self.request_der).public_bytes(Encoding.PEM)

    def import_certificate(
        self, order_id: str, certificates: tuple[bytes, ...]
    ) -> CertificateOrder:
        """Bind the issued leaf to this application, independently of trust."""
        if not 1 <= len(certificates) <= 64:
            raise ValueError("Expected an issued certificate bundle")
        certs = []
        for raw in certificates:
            if len(raw) > 131072:
                raise ValueError("Certificate too large")
            loader = (
                x509.load_pem_x509_certificate
                if raw.startswith(b"-----")
                else x509.load_der_x509_certificate
            )
            certs.append(loader(raw))
        chain = bind_chain(certs, load_request(self.request_der))
        return CertificateOrder(order_id, EnrollmentStatus.ISSUED, chain)

    def _checked(self, order):
        if order.status == EnrollmentStatus.ISSUED:
            return self.import_certificate(order.order_id, order.chain)
        return order

    async def submit_csr(self, csr: bytes) -> CertificateOrder:
        if self.gateway is None:
            raise NotImplementedError(
                "Configure a TrustAsia subscriber gateway"
            )
        if load_request(csr).public_bytes(Encoding.PEM) != self.prepare_csr():
            raise ValueError("CSR differs from subscriber request")
        return self._checked(await self.gateway.submit_csr(self.request_der))

    async def get_order(self, order_id: str) -> CertificateOrder:
        if self.gateway is None:
            raise NotImplementedError(
                "Configure a TrustAsia subscriber gateway"
            )
        order = await self.gateway.get_order(order_id)
        if order.order_id != order_id:
            raise ValueError("TrustAsia order mismatch")
        return self._checked(order)

    async def retrieve_certificate(self, order_id: str) -> tuple[bytes, ...]:
        order = await self.get_order(order_id)
        if order.status != EnrollmentStatus.ISSUED:
            raise ValueError("Certificate not issued")
        return order.chain
