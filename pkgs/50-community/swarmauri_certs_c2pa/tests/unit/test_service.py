import asyncio
from datetime import datetime, timedelta, UTC
import pytest
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization as ser
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509 import ocsp
from cryptography.x509.oid import (
    NameOID,
    ExtendedKeyUsageOID as EKU,
    AuthorityInformationAccessOID as AIA,
)
from swarmauri_certs_c2pa import C2paCertService

pytestmark = pytest.mark.unit
OID = x509.ObjectIdentifier
BASE = "1.3.6.1.4.1.62558."
ID = "c92fe8f7-f828-45f4-9420-f068c5186692"
DER = ser.Encoding.DER


def key():
    return ec.generate_private_key(ec.SECP256R1())


def subject(name):
    return x509.Name(
        [
            x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Example"),
            x509.NameAttribute(NameOID.COMMON_NAME, name),
        ]
    )


def fixture(case):
    now = datetime.now(UTC).replace(microsecond=0)
    day = timedelta(days=1)
    root, ca, leaf = key(), key(), key()

    def builder(label, issuer, k, signer, is_ca):
        return (
            x509.CertificateBuilder()
            .subject_name(subject(label))
            .issuer_name(subject(issuer))
            .public_key(k.public_key())
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - day)
            .not_valid_after(
                now + day * (370 if case == "lifetime" and not is_ca else 20)
            )
            .add_extension(x509.BasicConstraints(is_ca, None), True)
            .add_extension(
                x509.KeyUsage(
                    True,
                    not is_ca,
                    False,
                    False,
                    False,
                    is_ca,
                    is_ca,
                    None,
                    None,
                ),
                True,
            )
            .add_extension(
                x509.SubjectKeyIdentifier.from_public_key(k.public_key()),
                False,
            )
            .add_extension(
                x509.AuthorityKeyIdentifier.from_issuer_public_key(
                    signer.public_key()
                ),
                False,
            )
        )

    anchor = builder("Root", "Root", root, root, True).sign(
        root, hashes.SHA256()
    )
    issuer = builder("Issuer", "Root", ca, root, True).sign(
        root, hashes.SHA256()
    )
    credentials = builder("Service", "Issuer", leaf, ca, False)
    al = bytes.fromhex("060a2b0601040183e85e030a")
    for ext in (
        x509.ExtendedKeyUsage(
            [EKU.EMAIL_PROTECTION]
            + ([] if case == "eku" else [OID(BASE + "2.1")])
        ),
        x509.CertificatePolicies(
            [
                x509.PolicyInformation(
                    OID(BASE + ("1.2" if case == "policy" else "1.1")), None
                )
            ]
        ),
        x509.AuthorityInformationAccess(
            [
                x509.AccessDescription(
                    AIA.OCSP,
                    x509.UniformResourceIdentifier("http://ocsp.example"),
                )
            ]
        ),
        x509.UnrecognizedExtension(
            OID(BASE + "3"), al if case != "level" else al[:-1] + b"\x14"
        ),
        x509.UnrecognizedExtension(OID(BASE + "4"), b"\x0c\x24" + ID.encode()),
    ):
        credentials = credentials.add_extension(ext, False)
    cert = credentials.sign(ca, hashes.SHA256())
    other = builder("Other", "Issuer", leaf, ca, False).sign(
        ca, hashes.SHA256()
    )
    revoked = case == "revoked"
    delegated = case in ("delegate", "unauthorized")
    actor = key() if delegated else ca
    responder = issuer
    if delegated:
        responder = (
            builder("Delegate", "Issuer", actor, ca, False)
            .add_extension(
                x509.ExtendedKeyUsage(
                    [
                        EKU.OCSP_SIGNING
                        if case == "delegate"
                        else EKU.EMAIL_PROTECTION
                    ]
                ),
                False,
            )
            .add_extension(x509.OCSPNoCheck(), False)
            .sign(ca, hashes.SHA256())
        )
    response = (
        ocsp.OCSPResponseBuilder()
        .add_response(
            cert=other if case == "wrong_status" else cert,
            issuer=issuer,
            algorithm=hashes.SHA256(),
            cert_status=ocsp.OCSPCertStatus.REVOKED
            if revoked
            else ocsp.OCSPCertStatus.GOOD,
            this_update=now - day,
            next_update=now if case == "stale" else now + day,
            revocation_time=now - day if revoked else None,
            revocation_reason=None,
        )
        .responder_id(ocsp.OCSPResponderEncoding.HASH, responder)
    )
    if delegated:
        response = response.certificates([responder])
    raw = response.sign(actor, hashes.SHA256()).public_bytes(DER)
    if case == "tamper":
        raw = raw[:-1] + bytes([raw[-1] ^ 1])
    pinned = key() if case == "key" else leaf
    service = C2paCertService(
        product="Wrong" if case == "subject" else "Service",
        organization="Example",
        country="US",
        record_id=ID if case != "record" else ID[:-1] + "3",
        public_key_der=pinned.public_key().public_bytes(
            DER, ser.PublicFormat.SubjectPublicKeyInfo
        ),
    )
    opts = {
        "trust_roots": [anchor.public_bytes(DER)],
        "intermediates": [issuer.public_bytes(DER)],
        "opts": {"ocsp_der": raw},
    }
    if case == "chain":
        opts["intermediates"] = []
    if case == "expired":
        opts["check_time"] = int((now + day * 25).timestamp())
    return service, cert.public_bytes(DER), opts


@pytest.mark.parametrize(
    "case",
    [
        "valid",
        "delegate",
        "unauthorized",
        "lifetime",
        "eku",
        "policy",
        "level",
        "wrong_status",
        "stale",
        "tamper",
        "revoked",
        "key",
        "subject",
        "record",
        "chain",
        "expired",
    ],
)
def test_admission(case):
    service, cert, opts = fixture(case)
    result = asyncio.run(service.verify_cert(cert, **opts))
    assert result["valid"] == (case in ("valid", "delegate")), result
    if case == "valid":
        assert asyncio.run(service.parse_cert(cert))["extensions"]
        assert not asyncio.run(
            service.verify_cert(cert, check_revocation=False, **opts)
        )["valid"]
        assert not asyncio.run(service.verify_cert(cert))["valid"]
