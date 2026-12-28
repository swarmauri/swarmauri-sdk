"""Trufo registration authority and C2PA EST enrollment."""

import re
import time
from base64 import b64encode
from collections.abc import Awaitable, Callable
from typing import Literal

from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import ec
from pydantic import Field, HttpUrl, InstanceOf, model_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.certs import CertificateEnrollmentBase
from swarmauri_core.transports import IHttpClient
from swarmauri_certservice_est import EstCertService
from swarmauri_certservice_est.enrollment import load_request


@ComponentBase.register_type(CertificateEnrollmentBase, "TrufoCertService")
class TrufoCertService(EstCertService):
    """Supply an async compact-JWS signer for the registered instance."""

    type: Literal["TrufoCertService"] = "TrufoCertService"
    origin: HttpUrl = Field(
        default="https://test.ca.trufo.ai", validate_default=True, frozen=True
    )
    ra_origin: Literal[
        "https://test.api.trufo.ai",
        "https://api.trufo.ai",
        "https://eu.api.trufo.ai",
    ] = Field("https://test.api.trufo.ai", frozen=True)
    label: Literal["c2pa-l1", "c2pa-l2"] = Field("c2pa-l1", frozen=True)
    instance_id: str = Field(pattern=r"^gpi_[a-zA-Z0-9_-]+$", frozen=True)
    credential_id: str = Field(pattern=r"^gpic_[a-zA-Z0-9_-]+$", frozen=True)
    ra_client: InstanceOf[IHttpClient] = Field(
        exclude=True, repr=False, frozen=True
    )
    sign_assertion: Callable[[dict], Awaitable[str]] = Field(
        exclude=True, repr=False, frozen=True
    )
    previous_leaf_der: bytes | None = Field(
        None, exclude=True, repr=False, frozen=True
    )

    @model_validator(mode="after")
    def _environment(self):
        test = self.ra_origin == "https://test.api.trufo.ai"
        expected = (
            "https://test.ca.trufo.ai/" if test else "https://ca.trufo.ai/"
        )
        if str(self.origin) != expected or (test and self.label != "c2pa-l1"):
            raise ValueError("Incompatible Trufo environment or leaf type")
        if self.client is self.ra_client:
            raise ValueError("Use separate RA and EST clients")
        return self

    def supports(self):
        features = ("submit_csr", "cacerts")
        if self.previous_leaf_der:
            features += ("renew_certificate",)
        return {"features": features}

    async def _authorization(self, csr):
        key = load_request(csr).public_key()
        if not isinstance(key, ec.EllipticCurvePublicKey) or not isinstance(
            key.curve, (ec.SECP256R1, ec.SECP384R1)
        ):
            raise ValueError("Trufo requires P-256 or P-384")
        if self.previous_leaf_der is not None:
            old = x509.load_der_x509_certificate(self.previous_leaf_der)
            if old.public_key() == key:
                raise ValueError("Rekey before renewing")
        now = int(time.time())
        assertion = await self.sign_assertion(
            {
                "iss": self.instance_id,
                "sub": self.credential_id,
                "aud": "trufo-ra",
                "iat": now,
                "exp": now + 60,
            }
        )
        compact = r"[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+"
        if not re.fullmatch(compact, assertion):
            raise ValueError("Expected compact instance assertion")
        reply = await self.ra_client.arequest(
            "POST",
            self.ra_origin + "/ra/c2pa/csr-jwt",
            json={"client_assertion": assertion, "leaf_type": self.label},
            follow_redirects=False,
        )
        if reply.status_code != 200:
            raise ValueError(
                f"Trufo authorization failed ({reply.status_code})"
            )
        data = reply.json()
        token = data.get("csr_jwt") if isinstance(data, dict) else None
        if (
            not isinstance(token, str)
            or len(token) > 16384
            or not re.fullmatch(compact, token)
        ):
            raise ValueError("Invalid Trufo authorization response")
        return {
            "Authorization": "Basic "
            + b64encode((":" + token).encode()).decode()
        }

    async def renew_certificate(self, csr: bytes):
        """Trufo requires a fresh key, authorization and simpleenroll."""
        if not self.previous_leaf_der:
            raise ValueError(
                "Supply the previous certificate for rekey checks"
            )
        return await self.submit_csr(csr)
