"""EST simple enrollment with explicit, caller-controlled retries."""

from base64 import b64decode, b64encode
from datetime import UTC, datetime
from email.message import Message
from email.utils import parsedate_to_datetime
from hashlib import sha256
from math import ceil
from typing import Literal

from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding, pkcs7
from pydantic import Field, HttpUrl, InstanceOf, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.certs import CertificateEnrollmentBase
from swarmauri_certservice_est.order import CertificateOrder
from swarmauri_base.certs import EnrollmentStatus
from swarmauri_core.transports import IHttpClient

from .enrollment import bind_chain, load_request

_LIMIT = 1024 * 1024


def _delay(value: str) -> int:
    if value.isascii() and value.isdecimal() and len(value) <= 10:
        return int(value)
    try:
        when = parsedate_to_datetime(value)
        return max(0, ceil((when - datetime.now(UTC)).total_seconds()))
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("Expected Retry-After seconds or HTTP date") from exc


def _decode(headers, body):
    mime = Message()
    mime["Content-Type"] = headers.get("content-type", "")
    if (
        mime.get_content_type() != "application/pkcs7-mime"
        or str(mime.get_param("smime-type", "certs-only")).lower()
        != "certs-only"
    ):
        raise ValueError("Expected EST certificates-only response")
    der = b64decode(b"".join(body.split()), validate=True)
    certs = pkcs7.load_der_pkcs7_certificates(der)
    if not 1 <= len(certs) <= 64 or len(set(certs)) != len(certs):
        raise ValueError("Invalid certificate set")
    return certs


@ComponentBase.register_type(CertificateEnrollmentBase, "EstCertService")
class EstCertService(CertificateEnrollmentBase):
    """RFC 7030 / RFC 8951. Use a TLS-verifying, authenticated client."""

    type: Literal["EstCertService"] = "EstCertService"
    client: InstanceOf[IHttpClient] = Field(
        exclude=True, repr=False, frozen=True
    )
    origin: HttpUrl = Field(frozen=True)
    label: str | None = Field(None, pattern=r"^[A-Za-z0-9_-]+$", frozen=True)

    @field_validator("origin")
    @classmethod
    def _origin(cls, url):
        if (
            url.scheme != "https"
            or url.path != "/"
            or any(
                x is not None
                for x in (url.username, url.password, url.query, url.fragment)
            )
        ):
            raise ValueError("Expected a dedicated HTTPS origin")
        return url

    @field_validator("label")
    @classmethod
    def _label(cls, label):
        if label and label.lower() in {
            "cacerts",
            "simpleenroll",
            "simplereenroll",
            "csrattrs",
            "serverkeygen",
            "fullcmc",
        }:
            raise ValueError("Reserved EST label")
        return label

    def supports(self):
        return {"features": ("submit_csr", "renew_certificate", "cacerts")}

    def _reference_scope(self, op):
        return f"{self.origin}|{self.label or ''}|{op}|".encode()

    def _endpoint(self, op):
        prefix = f"{self.origin}.well-known/est/"
        return prefix + (self.label + "/" if self.label else "") + op

    async def _authorization(self, csr):
        return {}

    async def _exchange(self, op, csr=None):
        url = self._endpoint(op)
        headers = {
            "Accept": "application/pkcs7-mime",
            "Accept-Encoding": "identity",
        }
        if csr is not None:
            headers.update(await self._authorization(csr))
            headers["Content-Type"] = "application/pkcs10"
        async with self.client.astream(
            "GET" if csr is None else "POST",
            url,
            headers=headers,
            body=b"" if csr is None else b64encode(csr),
            follow_redirects=False,
        ) as response:
            status = response.status_code
            fields = {k.lower(): v for k, v in response.headers.items()}
            data = bytearray()
            if status == 200:
                if (
                    fields.get("content-encoding", "identity").lower()
                    != "identity"
                ):
                    raise ValueError("Unexpected EST content encoding")
                async for chunk in response.aiter_bytes():
                    if len(data) + len(chunk) > _LIMIT:
                        raise ValueError("EST response too large")
                    data.extend(chunk)
            return status, fields, bytes(data)

    async def cacerts(self) -> tuple[bytes, ...]:
        """Return untrusted CA candidates. Confirm anchors out of band."""
        status, headers, body = await self._exchange("cacerts")
        if status != 200:
            raise ValueError(f"EST CA retrieval failed ({status})")
        certs = _decode(headers, body)
        for cert in certs:
            if not cert.extensions.get_extension_for_class(
                x509.BasicConstraints
            ).value.ca:
                raise ValueError("Expected CA certificates")
        return tuple(c.public_bytes(Encoding.DER) for c in certs)

    async def _enroll(self, op, csr):
        request = load_request(csr)
        der = request.public_bytes(Encoding.DER)
        ref = sha256(self._reference_scope(op) + der).hexdigest()
        status, headers, body = await self._exchange(op, der)
        if status == 202:
            return CertificateOrder(
                ref,
                EnrollmentStatus.PENDING,
                retry_after=_delay(headers.get("retry-after", "")),
            )
        if status in (401, 403):
            return CertificateOrder(ref, EnrollmentStatus.DENIED)
        if status != 200:
            raise ValueError(f"EST enrollment failed ({status})")
        chain = bind_chain(_decode(headers, body), request)
        return CertificateOrder(ref, EnrollmentStatus.ISSUED, chain)

    async def submit_csr(self, csr: bytes) -> CertificateOrder:
        return await self._enroll("simpleenroll", csr)

    async def renew_certificate(self, csr: bytes) -> CertificateOrder:
        return await self._enroll("simplereenroll", csr)
