"""Verify a single stapled response against an already trusted issuer."""

from datetime import datetime, timedelta
from cryptography import x509
from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
from cryptography.hazmat.primitives.asymmetric import ec, ed25519, rsa, padding
from cryptography.x509 import ocsp
from cryptography.x509.oid import (
    ExtendedKeyUsageOID,
    SignatureAlgorithmOID as Sig,
)

_LIMIT = 1024 * 1024


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _responder(response, issuer, now):
    for cert in [issuer, *response.certificates]:
        key = cert.public_key()
        if response.responder_name is not None:
            matches = cert.subject == response.responder_name
        else:
            matches = (
                x509.SubjectKeyIdentifier.from_public_key(key).digest
                == response.responder_key_hash
            )
        if not matches:
            continue
        if cert != issuer:
            cert.verify_directly_issued_by(issuer)
            ext = cert.extensions.get_extension_for_class
            _require(
                ExtendedKeyUsageOID.OCSP_SIGNING
                in ext(x509.ExtendedKeyUsage).value,
                "unauthorized_responder",
            )
            _require(
                ext(x509.KeyUsage).value.digital_signature
                and not ext(x509.BasicConstraints).value.ca,
                "invalid_responder_usage",
            )
            _require(
                ext(x509.OCSPNoCheck).value is not None,
                "responder_status_required",
            )
            _require(
                not any(
                    e.critical
                    and not isinstance(
                        e.value,
                        (
                            x509.KeyUsage,
                            x509.BasicConstraints,
                            x509.ExtendedKeyUsage,
                        ),
                    )
                    for e in cert.extensions
                ),
                "unsupported_responder_extension",
            )
        _require(
            cert.not_valid_before_utc
            <= response.produced_at_utc
            <= now
            <= cert.not_valid_after_utc,
            "responder_expired",
        )
        args = (response.signature, response.tbs_response_bytes)
        oid = response.signature_algorithm_oid
        if isinstance(key, ec.EllipticCurvePublicKey) and oid in (
            Sig.ECDSA_WITH_SHA256,
            Sig.ECDSA_WITH_SHA384,
            Sig.ECDSA_WITH_SHA512,
        ):
            key.verify(*args, ec.ECDSA(response.signature_hash_algorithm))
        elif isinstance(key, rsa.RSAPublicKey) and oid in (
            Sig.RSA_WITH_SHA256,
            Sig.RSA_WITH_SHA384,
            Sig.RSA_WITH_SHA512,
        ):
            key.verify(
                *args, padding.PKCS1v15(), response.signature_hash_algorithm
            )
        elif isinstance(key, ed25519.Ed25519PublicKey) and oid == Sig.ED25519:
            key.verify(*args)
        else:
            raise ValueError("unsupported_responder_signature")
        return
    raise ValueError("unrecognized_responder")


def verify_status(
    cert: x509.Certificate, issuer: x509.Certificate, der: bytes, now: datetime
) -> dict:
    """Check leaf status only. A caller must establish trust in issuer."""
    try:
        _require(0 < len(der) <= _LIMIT, "invalid_response_size")
        cert.verify_directly_issued_by(issuer)
        _require(
            issuer.extensions.get_extension_for_class(
                x509.BasicConstraints
            ).value.ca,
            "issuer_not_ca",
        )
        _require(
            cert.not_valid_before_utc <= now <= cert.not_valid_after_utc,
            "leaf_expired",
        )
        response = ocsp.load_der_ocsp_response(der)
        _require(
            response.response_status == ocsp.OCSPResponseStatus.SUCCESSFUL,
            "unsuccessful_response",
        )
        (item,) = response.responses
        _require(
            not any(
                e.critical
                for e in (*response.extensions, *response.single_extensions)
            ),
            "unsupported_critical_extension",
        )
        request = (
            ocsp.OCSPRequestBuilder()
            .add_certificate(cert, issuer, item.hash_algorithm)
            .build()
        )
        _require(
            item.serial_number == request.serial_number
            and item.issuer_name_hash == request.issuer_name_hash
            and item.issuer_key_hash == request.issuer_key_hash,
            "wrong_cert_id",
        )
        _responder(response, issuer, now)
        start = item.this_update_utc
        end = item.next_update_utc
        _require(
            start <= response.produced_at_utc <= now
            and now - start <= timedelta(days=7)
            and end is not None
            and now < end,
            "stale_response",
        )
        good = item.certificate_status == ocsp.OCSPCertStatus.GOOD
        return {
            "valid": good,
            "reason": None if good else item.certificate_status.name.lower(),
            "ocsp_checked": True,
            "this_update": start.timestamp(),
            "next_update": end.timestamp(),
        }
    except (
        TypeError,
        ValueError,
        InvalidSignature,
        UnsupportedAlgorithm,
        x509.ExtensionNotFound,
        x509.DuplicateExtension,
    ):
        return {
            "valid": False,
            "reason": "invalid_ocsp_response",
            "ocsp_checked": False,
        }
