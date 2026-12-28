"""SSL.com Web Services orders for explicitly provisioned products."""

import re
from base64 import b64decode
from typing import Literal
from urllib.parse import urlencode

from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding
from pydantic import Field, InstanceOf, SecretStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.certs import CertificateEnrollmentBase
from swarmauri_certservice_est.order import CertificateOrder
from swarmauri_base.certs import EnrollmentStatus
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_est.enrollment import bind_chain, load_request


def _reference(value):
    if not isinstance(value, str) or not re.fullmatch(
        r"co-[a-zA-Z0-9-]{1,100}", value
    ):
        raise ValueError("Invalid SWS order reference")
    return value


@ComponentBase.register_type(CertificateEnrollmentBase, "SslComCertService")
class SslComCertService(CertificateEnrollmentBase):
    """One CSR per instance. Reconstruct with the same CSR for retrieval."""

    type: Literal["SslComCertService"] = "SslComCertService"
    client: InstanceOf[IHttpClient] = Field(
        exclude=True, repr=False, frozen=True
    )
    account_key: SecretStr = Field(
        exclude=True, repr=False, min_length=1, frozen=True
    )
    secret_key: SecretStr = Field(
        exclude=True, repr=False, min_length=1, frozen=True
    )
    product: str = Field(min_length=1, max_length=128, frozen=True)
    period: int = Field(gt=0, strict=True, frozen=True)
    revoke_entire_order: str | None = Field(
        None, pattern=r"^co-[a-zA-Z0-9-]{1,100}$", frozen=True
    )
    production: bool = Field(False, strict=True, frozen=True)
    registrant: dict[str, str] = Field(
        default_factory=dict, exclude=True, repr=False
    )
    request_der: bytes = Field(exclude=True, repr=False, frozen=True)

    def supports(self):
        features = ("submit_csr", "get_order", "retrieve_certificate")
        if self.revoke_entire_order:
            features += ("revoke_certificate",)
        return {"features": features}

    async def _call(self, method, path, **fields):
        origin = (
            "https://sws.sslpki.com"
            if self.production
            else "https://sws-test.sslpki.com"
        )
        fields.update(
            account_key=self.account_key.get_secret_value(),
            secret_key=self.secret_key.get_secret_value(),
        )
        # SWS GET uses form data in the request body. Keep secrets out of URLs.
        options = (
            {
                "body": urlencode(fields).encode(),
                "headers": {
                    "Content-Type": "application/x-www-form-urlencoded"
                },
            }
            if method == "GET"
            else {"json": fields}
        )
        response = await self.client.arequest(
            method, origin + path, follow_redirects=False, **options
        )
        if response.status_code not in (200, 201, 202):
            raise ValueError(f"SWS request failed ({response.status_code})")
        data = response.json()
        if (
            not isinstance(data, dict)
            or data.get("errors")
            or data.get("error")
        ):
            raise ValueError("Invalid SWS response")
        return data

    def _order(self, ref, data):
        if (
            data.get("ref", ref) != ref
            or str(data.get("product", self.product)) != self.product
        ):
            raise ValueError("SWS order mismatch")
        status = str(data.get("order_status", "")).lower()
        if status in ("rejected", "denied"):
            return CertificateOrder(ref, EnrollmentStatus.DENIED)
        if status in ("revoked", "canceled", "cancelled", "failed", "expired"):
            return CertificateOrder(ref, EnrollmentStatus.FAILED)
        if status in (
            "pending",
            "validation required",
            "processing",
            "validating, please wait",
            "waiting on contacts information from customer",
            "paid",
            "validating",
        ):
            return CertificateOrder(ref, EnrollmentStatus.PENDING)
        if status != "issued":
            raise ValueError("Unrecognized SWS order state")
        items = data.get("certificates")
        if isinstance(items, str):
            items = [items]
        if not isinstance(items, list) or not 1 <= len(items) <= 64:
            raise ValueError("Missing SWS certificates")
        certs = []
        for item in items:
            if not isinstance(item, str) or len(item) > 131072:
                raise ValueError("Invalid SWS certificate")
            der = b64decode("".join(item.split()), validate=True)
            certs.append(x509.load_der_x509_certificate(der))
        return CertificateOrder(
            ref,
            EnrollmentStatus.ISSUED,
            bind_chain(certs, load_request(self.request_der)),
        )

    async def submit_csr(self, csr: bytes) -> CertificateOrder:
        request = load_request(csr)
        if request.public_bytes(Encoding.DER) != self.request_der:
            raise ValueError("CSR differs from pinned request")
        fields = dict(self.registrant)
        if fields.keys() & {
            "account_key",
            "secret_key",
            "product",
            "period",
            "csr",
        }:
            raise ValueError("Reserved order field")
        fields.update(
            product=self.product,
            period=str(self.period),
            csr="".join(
                request.public_bytes(Encoding.PEM).decode().splitlines()
            ),
        )
        data = await self._call("POST", "/certificates", **fields)
        ref = _reference(data.get("ref"))
        if not data.get("order_status") or (
            data["order_status"] == "issued" and not data.get("certificates")
        ):
            return await self.get_order(ref)
        return self._order(ref, data)

    async def get_order(self, order_id: str) -> CertificateOrder:
        path = (
            f"/certificate/{_reference(order_id)}"
            "?response_type=individually&response_encoding=base64"
        )
        return self._order(order_id, await self._call("GET", path))

    async def retrieve_certificate(self, order_id: str) -> tuple[bytes, ...]:
        order = await self.get_order(order_id)
        if order.status != EnrollmentStatus.ISSUED:
            raise ValueError("Certificate not issued")
        return order.chain

    async def revoke_certificate(self, order_id: str, *, reason: str) -> None:
        """Revoke all certificates under the explicitly authorized order."""
        if order_id != self.revoke_entire_order:
            raise ValueError("Explicit whole-order authorization required")
        if not reason.strip():
            raise ValueError("Missing revocation reason")
        await self.retrieve_certificate(order_id)
        result = await self._call(
            "DELETE", "/certificate/" + _reference(order_id), reason=reason
        )
        if result.get("status") != "revoked":
            raise ValueError("Unconfirmed revocation")
