"""Version-pinned PKCS#10 requests made inside OpenBao Transit."""

from typing import Literal

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID, SignatureAlgorithmOID
from pydantic import Field, HttpUrl, InstanceOf, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.certs import CertServiceBase
from swarmauri_core.certs.ICertService import SubjectSpec
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.transports import IHttpClient

_PROFILES = {
    "secp256r1": (
        "ES256",
        hashes.SHA256,
        SignatureAlgorithmOID.ECDSA_WITH_SHA256,
    ),
    "secp384r1": (
        "ES384",
        hashes.SHA384,
        SignatureAlgorithmOID.ECDSA_WITH_SHA384,
    ),
    "secp521r1": (
        "ES512",
        hashes.SHA512,
        SignatureAlgorithmOID.ECDSA_WITH_SHA512,
    ),
}

_FIELDS = {
    "C": NameOID.COUNTRY_NAME,
    "ST": NameOID.STATE_OR_PROVINCE_NAME,
    "L": NameOID.LOCALITY_NAME,
    "O": NameOID.ORGANIZATION_NAME,
    "OU": NameOID.ORGANIZATIONAL_UNIT_NAME,
    "CN": NameOID.COMMON_NAME,
    "emailAddress": NameOID.EMAIL_ADDRESS,
}


@ComponentBase.register_type(CertServiceBase, "OpenBaoCertService")
class OpenBaoCertService(CertServiceBase):
    """Use a dedicated enrollment client and an independently pinned SPKI."""

    type: Literal["OpenBaoCertService"] = "OpenBaoCertService"
    client: InstanceOf[IHttpClient] = Field(
        exclude=True, repr=False, frozen=True
    )
    vault: HttpUrl = Field(frozen=True)
    name: str = Field(pattern=r"^[a-zA-Z0-9_-]+$", frozen=True)
    version_number: int = Field(gt=0, strict=True, frozen=True)

    @field_validator("vault")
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
            raise ValueError("Expected an HTTPS origin without credentials")
        return url

    def supports(self):
        return {
            "features": ("csr",),
            "algs": tuple(profile[0] for profile in _PROFILES.values()),
        }

    async def create_csr(
        self,
        key: ICryptoKeyRef,
        subject: SubjectSpec,
        *,
        san=None,
        extensions=None,
        sig_alg=None,
        challenge_password=None,
        output_der=False,
        opts=None,
    ) -> bytes:
        if (
            key.kid != self.name
            or type(key.version) is not int
            or key.version != self.version_number
            or key.key_type != KeyType.EC
            or KeyUse.SIGN not in key.uses
            or key.export_policy != ExportPolicy.NONE
            or key.material is not None
            or not key.public
        ):
            raise ValueError("Expected a pinned, non-exportable signing key")
        if (
            san
            or extensions
            or challenge_password is not None
            or opts
            or subject.keys() - _FIELDS.keys()
        ):
            raise ValueError("Unsupported CSR parameters")
        raw = (
            key.public.encode("ascii")
            if isinstance(key.public, str)
            else key.public
        )
        pub = (
            ser.load_pem_public_key(raw)
            if raw.startswith(b"-----")
            else ser.load_der_public_key(raw)
        )
        if (
            not isinstance(pub, ec.EllipticCurvePublicKey)
            or pub.curve.name not in _PROFILES
        ):
            raise ValueError("Expected a P-256, P-384 or P-521 public key")
        alg, digest, expected_oid = _PROFILES[pub.curve.name]
        if sig_alg not in (None, alg):
            raise ValueError("CSR algorithm does not match the pinned curve")
        dn = x509.Name(
            [
                x509.NameAttribute(oid, subject[k])
                for k, oid in _FIELDS.items()
                if k in subject
            ]
        )
        body = {"version": self.version_number}
        if subject:
            # Transit replaces the temporary template key with the pinned key.
            template = (
                x509.CertificateSigningRequestBuilder()
                .subject_name(dn)
                .sign(ec.generate_private_key(pub.curve), digest())
            )
            body["csr"] = template.public_bytes(ser.Encoding.PEM).decode(
                "ascii"
            )
        response = await self.client.arequest(
            "POST",
            f"{self.vault}v1/transit/keys/{self.name}/csr",
            json=body,
            follow_redirects=False,
        )
        if response.status_code != 200:
            raise ValueError("Transit CSR request failed")
        pem = response.json()["data"]["csr"]
        if not isinstance(pem, str) or len(pem) > 65536:
            raise ValueError("Invalid CSR response")
        csr = x509.load_pem_x509_csr(pem.encode("ascii"))
        if (
            csr.signature_algorithm_oid != expected_oid
            or not csr.is_signature_valid
            or csr.public_key() != pub
            or csr.subject != dn
            or csr.extensions
            or any(
                a.oid.dotted_string != "1.2.840.113549.1.9.14"
                for a in csr.attributes
            )
        ):
            raise ValueError("Unexpected CSR key, signature or subject")
        return csr.public_bytes(
            ser.Encoding.DER if output_der else ser.Encoding.PEM
        )
