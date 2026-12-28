"""Offline admission of Level 1 C2PA ES256 claim signing certificates."""

from datetime import UTC, datetime, timedelta
from typing import Literal
from urllib.parse import urlsplit
from uuid import UUID

from cryptography import x509
from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import (
    AuthorityInformationAccessOID as AIA,
    ExtendedKeyUsageOID as EKU,
    NameOID,
)
from OpenSSL import crypto
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.certs import CertServiceBase
from swarmauri_certs_ocspverify.status import verify_status

_OID = "1.3.6.1.4.1.62558."
# DER OBJECT IDENTIFIER 1.3.6.1.4.1.62558.3.10
_AL1 = bytes.fromhex("06 0a 2b 06 01 04 01 83 e8 5e 03 0a")


def _require(condition, reason):
    if not condition:
        raise ValueError(reason)


def _load(data):
    if data.startswith(b"-----"):
        (cert,) = x509.load_pem_x509_certificates(data)
        return cert
    return x509.load_der_x509_certificate(data)


def _path(leaf, roots, intermediates, now):
    store = crypto.X509Store()
    store.set_time(now)
    store.set_flags(crypto.X509StoreFlags.PARTIAL_CHAIN)
    for data in roots:
        anchor = _load(data)
        _require(
            anchor.extensions.get_extension_for_class(
                x509.BasicConstraints
            ).value.ca,
            "anchor_not_ca",
        )
        store.add_cert(crypto.X509.from_cryptography(anchor))
    ctx = crypto.X509StoreContext(
        store,
        crypto.X509.from_cryptography(leaf),
        [crypto.X509.from_cryptography(_load(i)) for i in intermediates],
    )
    chain = [c.to_cryptography() for c in ctx.get_verified_chain()]
    _require(len(chain) >= 2, "missing_issuer")
    return chain


def _extension(cert, kind, critical=False):
    ext = (
        cert.extensions.get_extension_for_oid(kind)
        if isinstance(kind, x509.ObjectIdentifier)
        else cert.extensions.get_extension_for_class(kind)
    )
    _require(ext.critical == critical, "extension_criticality")
    return ext.value


def _check_profile(leaf, issuer):
    _require(
        leaf.version == x509.Version.v3
        and 0 < leaf.serial_number.bit_length() <= 159,
        "invalid_leaf",
    )
    _require(
        timedelta(0)
        < leaf.not_valid_after_utc - leaf.not_valid_before_utc
        <= timedelta(days=366),
        "invalid_lifetime",
    )
    _require(not _extension(leaf, x509.BasicConstraints, True).ca, "ca_leaf")
    usage = _extension(leaf, x509.KeyUsage, True)
    _require(
        usage.digital_signature
        and usage.content_commitment
        and not (
            usage.key_cert_sign
            or usage.crl_sign
            or usage.key_agreement
            or usage.key_encipherment
            or usage.data_encipherment
        ),
        "invalid_key_usage",
    )
    eku = _extension(leaf, x509.ExtendedKeyUsage)
    _require(
        x509.ObjectIdentifier(_OID + "2.1") in eku
        and (
            EKU.EMAIL_PROTECTION in eku
            or x509.ObjectIdentifier("1.3.6.1.5.5.7.3.36") in eku
        ),
        "invalid_eku",
    )
    policies = _extension(leaf, x509.CertificatePolicies)
    _require(
        any(
            p.policy_identifier.dotted_string == _OID + "1.1" for p in policies
        ),
        "missing_policy",
    )
    ski = x509.SubjectKeyIdentifier.from_public_key
    _require(
        _extension(leaf, x509.SubjectKeyIdentifier) == ski(leaf.public_key()),
        "invalid_ski",
    )
    _require(
        _extension(leaf, x509.AuthorityKeyIdentifier).key_identifier
        == _extension(issuer, x509.SubjectKeyIdentifier).digest
        == ski(issuer.public_key()).digest,
        "invalid_aki",
    )
    locations = _extension(leaf, x509.AuthorityInformationAccess)
    _require(
        any(a.access_method == AIA.OCSP for a in locations), "missing_ocsp"
    )
    for a in locations:
        _require(
            isinstance(a.access_location, x509.UniformResourceIdentifier),
            "invalid_aia",
        )
        url = urlsplit(a.access_location.value)
        _require(
            url.scheme == "http"
            and url.hostname
            and url.username is None
            and not url.fragment,
            "invalid_aia",
        )
    _require(
        _extension(leaf, x509.ObjectIdentifier(_OID + "3")).value == _AL1,
        "invalid_assurance",
    )


@ComponentBase.register_type(CertServiceBase, "C2paCertService")
class C2paCertService(CertServiceBase):
    """Bind product and SPKI to the claim certificate."""

    type: Literal["C2paCertService"] = "C2paCertService"
    product: str = Field(min_length=1, pattern=r"^[ -~]+$", frozen=True)
    organization: str = Field(min_length=1, pattern=r"^[ -~]+$", frozen=True)
    country: str = Field(pattern=r"^[A-Z]{2}$", frozen=True)
    unit: str | None = Field(
        None, min_length=1, pattern=r"^[ -~]+$", frozen=True
    )
    record_id: UUID = Field(frozen=True)
    public_key_der: bytes = Field(exclude=True, repr=False, frozen=True)

    def supports(self):
        return {"features": ("verify", "parse"), "algs": ("ES256",)}

    async def parse_cert(self, cert, *, include_extensions=True, opts=None):
        if opts:
            raise ValueError("Unsupported parse options")
        leaf = _load(cert)
        result = {
            "subject": leaf.subject.rfc4514_string(),
            "issuer": leaf.issuer.rfc4514_string(),
            "sha256": leaf.fingerprint(hashes.SHA256()).hex(),
            "not_after": int(leaf.not_valid_after_utc.timestamp()),
        }
        if include_extensions:
            result["extensions"] = [
                e.oid.dotted_string for e in leaf.extensions
            ]
        return result

    def _identity(self, leaf):
        expected = {
            NameOID.COMMON_NAME: self.product,
            NameOID.ORGANIZATION_NAME: self.organization,
            NameOID.COUNTRY_NAME: self.country,
        }
        if self.unit:
            expected[NameOID.ORGANIZATIONAL_UNIT_NAME] = self.unit
        _require(
            len(leaf.subject) == len(expected)
            and {a.oid: a.value for a in leaf.subject} == expected,
            "product_mismatch",
        )
        _require(
            _extension(leaf, x509.ObjectIdentifier(_OID + "4")).value
            == b"\x0c\x24" + str(self.record_id).encode("ascii"),
            "record_mismatch",
        )
        key = leaf.public_key()
        _require(
            isinstance(key, ec.EllipticCurvePublicKey)
            and isinstance(key.curve, ec.SECP256R1)
            and key.public_bytes(
                serialization.Encoding.DER,
                serialization.PublicFormat.SubjectPublicKeyInfo,
            )
            == self.public_key_der,
            "key_mismatch",
        )

    async def verify_cert(
        self,
        cert,
        *,
        trust_roots=None,
        intermediates=None,
        check_time=None,
        check_revocation=True,
        opts=None,
    ):
        """Require approved anchors and signed leaf status."""
        if (
            not trust_roots
            or not check_revocation
            or not opts
            or set(opts) != {"ocsp_der"}
        ):
            return {"valid": False, "reason": "missing_trust_or_status"}
        try:
            now = (
                datetime.now(UTC)
                if check_time is None
                else datetime.fromtimestamp(check_time, UTC)
            )
            leaf = _load(cert)
            self._identity(leaf)
            chain = _path(leaf, trust_roots, intermediates or (), now)
            _check_profile(leaf, chain[1])
            return verify_status(leaf, chain[1], opts["ocsp_der"], now)
        except (
            ValueError,
            TypeError,
            InvalidSignature,
            UnsupportedAlgorithm,
            x509.ExtensionNotFound,
            x509.DuplicateExtension,
            crypto.X509StoreContextError,
            crypto.Error,
        ):
            return {"valid": False, "reason": "invalid_chain_or_profile"}
