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
        self._unsupported_certificate_operation("submit_csr")

    async def get_order(self, order_id: str) -> ICertificateOrder:
        self._unsupported_certificate_operation("get_order")

    async def retrieve_certificate(self, order_id: str) -> tuple[bytes, ...]:
        self._unsupported_certificate_operation("retrieve_certificate")

    async def renew_certificate(self, csr: bytes) -> ICertificateOrder:
        self._unsupported_certificate_operation("renew_certificate")

    async def revoke_certificate(self, order_id: str, *, reason: str) -> None:
        self._unsupported_certificate_operation("revoke_certificate")
