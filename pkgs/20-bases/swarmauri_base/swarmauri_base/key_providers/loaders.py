"""Helper functions for loading private keys and certificate chains."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cryptography import x509


def load_pem_private_key_and_chain(
    pem_bytes: bytes,
    password: bytes | None,
) -> tuple[object, list[x509.Certificate]]:
    """Load a PEM private key and return it with any provided certificate
    chain."""

    from cryptography.hazmat.primitives import serialization

    private_key = serialization.load_pem_private_key(
        pem_bytes, password=password
    )
    return private_key, []


def load_der_private_key_and_chain(
    der_bytes: bytes,
    password: bytes | None,
) -> tuple[object, list[x509.Certificate]]:
    """Load a DER private key and associated chain if available."""

    from cryptography.hazmat.primitives import serialization

    private_key = serialization.load_der_private_key(
        der_bytes, password=password
    )
    return private_key, []


def load_pfx_key_and_chain(
    pfx_bytes: bytes,
    password: bytes | None,
) -> tuple[object, list[x509.Certificate]]:
    """Load a PKCS#12 archive returning the key and certificate chain."""

    from cryptography.hazmat.primitives.serialization import pkcs12

    private_key, cert, extra = pkcs12.load_key_and_certificates(
        pfx_bytes, password=password
    )
    chain: list[x509.Certificate] = []
    if cert is not None:
        chain.append(cert)
    if extra:
        chain.extend(extra)
    if private_key is None:
        raise ValueError("PKCS#12 archive does not contain a private key")
    return private_key, chain


__all__ = [
    "load_der_private_key_and_chain",
    "load_pem_private_key_and_chain",
    "load_pfx_key_and_chain",
]
