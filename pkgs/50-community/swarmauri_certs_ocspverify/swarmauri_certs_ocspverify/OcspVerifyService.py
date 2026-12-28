from __future__ import annotations

from typing import Any, Dict, Iterable, Literal, Mapping, Optional, Sequence

from datetime import UTC, datetime
import httpx
from cryptography.hazmat.primitives import hashes
from .status import verify_status
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from cryptography.x509.ocsp import OCSPRequestBuilder

from swarmauri_base.certs.CertServiceBase import CertServiceBase


class OcspVerifyService(CertServiceBase):
    """OCSP verification service compliant with RFC 6960 and RFC 5280.

    - Implements ``verify_cert`` using OCSP responders advertised in the
      certificate's
      Authority Information Access extension.
    - ``parse_cert`` extracts subject/issuer, dates, and OCSP URLs.
    - ``create_csr``/``create_self_signed``/``sign_cert`` are not implemented
      (verify-only service).
    """

    type: Literal["OcspVerifyService"] = "OcspVerifyService"

    def supports(self) -> Mapping[str, Iterable[str]]:
        return {"features": ("verify", "parse", "ocsp")}

    async def create_csr(self, *a, **kw):
        raise NotImplementedError("OcspVerifyService does not create CSRs.")

    async def create_self_signed(self, *a, **kw):
        raise NotImplementedError(
            "OcspVerifyService does not issue certificates."
        )

    async def sign_cert(self, *a, **kw):
        raise NotImplementedError(
            "OcspVerifyService does not sign certificates."
        )

    async def verify_cert(
        self,
        cert: bytes,
        *,
        trust_roots: Optional[Sequence[bytes]] = None,
        intermediates: Optional[Sequence[bytes]] = None,
        check_time: Optional[int] = None,
        check_revocation: bool = True,
        opts: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        cert_obj = x509.load_pem_x509_certificate(cert, default_backend())
        if not intermediates:
            raise ValueError(
                (
                    "OCSP verification requires issuer certificate in "
                    "'intermediates'"
                )
            )
        issuer_obj = x509.load_pem_x509_certificate(
            intermediates[0], default_backend()
        )
        try:
            aia = cert_obj.extensions.get_extension_for_oid(
                x509.ExtensionOID.AUTHORITY_INFORMATION_ACCESS
            )
            ocsp_urls = [
                d.access_location.value
                for d in aia.value
                if d.access_method == x509.AuthorityInformationAccessOID.OCSP
            ]
        except x509.ExtensionNotFound:
            ocsp_urls = []

        options = opts or {}
        if not check_revocation or options.keys() - {
            "response_der",
            "responder_url",
        }:
            raise ValueError("Expected OCSP verification options")
        raw = options.get("response_der")
        if raw is None:
            if not ocsp_urls:
                return {
                    "valid": False,
                    "reason": "no_ocsp_url",
                    "ocsp_checked": False,
                }
            # A certificate is not authorization to access arbitrary URLs.
            url = options.get("responder_url")
            if not url or url not in ocsp_urls:
                raise ValueError(
                    "Explicit trusted OCSP responder URL required"
                )
            cert_obj.verify_directly_issued_by(issuer_obj)
            req = (
                OCSPRequestBuilder()
                .add_certificate(cert_obj, issuer_obj, hashes.SHA256())
                .build()
            )
            async with httpx.AsyncClient(
                timeout=10, trust_env=False
            ) as client:
                async with client.stream(
                    "POST",
                    url,
                    content=req.public_bytes(serialization.Encoding.DER),
                    headers={
                        "Content-Type": "application/ocsp-request",
                        "Accept-Encoding": "identity",
                    },
                ) as resp:
                    if resp.status_code != 200:
                        raise ValueError("OCSP request failed")
                    payload = bytearray()
                    async for chunk in resp.aiter_raw():
                        if len(payload) + len(chunk) > 1024 * 1024:
                            raise ValueError("OCSP response too large")
                        payload.extend(chunk)
                    raw = bytes(payload)
        now = (
            datetime.now(UTC)
            if check_time is None
            else datetime.fromtimestamp(check_time, UTC)
        )
        return verify_status(cert_obj, issuer_obj, raw, now)

    async def parse_cert(
        self,
        cert: bytes,
        *,
        include_extensions: bool = True,
        opts: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        obj = x509.load_pem_x509_certificate(cert, default_backend())
        out: Dict[str, Any] = {
            "subject": obj.subject.rfc4514_string(),
            "issuer": obj.issuer.rfc4514_string(),
            "not_before": int(obj.not_valid_before_utc.timestamp()),
            "not_after": int(obj.not_valid_after_utc.timestamp()),
        }
        if include_extensions:
            try:
                aia = obj.extensions.get_extension_for_oid(
                    x509.ExtensionOID.AUTHORITY_INFORMATION_ACCESS
                )
                ocsp_urls = [
                    d.access_location.value
                    for d in aia.value
                    if d.access_method
                    == x509.AuthorityInformationAccessOID.OCSP
                ]
                out["ocsp_urls"] = ocsp_urls
            except x509.ExtensionNotFound:
                out["ocsp_urls"] = []
        return out
