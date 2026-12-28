"""Shared certificate enrollment capability without mandatory CA key access."""

from typing import Literal

from swarmauri_core.certs import ICertificateOrder, ICertificateEnrollment
from swarmauri_base.ComponentBase import ComponentBase

from .CertServiceBase import CertServiceBase


@ComponentBase.register_model()
class CertificateEnrollmentBase(CertServiceBase, ICertificateEnrollment):
    type: Literal["CertificateEnrollmentBase"] = "CertificateEnrollmentBase"

    def supports(self):
        return {"features": ()}

    async def submit_csr(self, csr: bytes) -> ICertificateOrder:
        raise NotImplementedError("CSR submission unsupported")

    async def get_order(self, order_id: str) -> ICertificateOrder:
        raise NotImplementedError("Order lookup unsupported")

    async def retrieve_certificate(self, order_id: str) -> tuple[bytes, ...]:
        raise NotImplementedError("Order retrieval unsupported")

    async def renew_certificate(self, csr: bytes) -> ICertificateOrder:
        raise NotImplementedError("Re-enrollment unsupported")

    async def revoke_certificate(self, order_id: str, *, reason: str) -> None:
        raise NotImplementedError("Revocation unsupported")
