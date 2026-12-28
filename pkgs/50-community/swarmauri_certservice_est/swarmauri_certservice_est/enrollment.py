"""CSR validation and leaf-first X.509 response binding for CA adapters."""

from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding


def load_request(csr: bytes) -> x509.CertificateSigningRequest:
    """Parse a bounded signed PKCS#10 request."""
    if not 0 < len(csr) <= 65536:
        raise ValueError("Invalid CSR length")
    request = (
        x509.load_pem_x509_csr
        if csr.startswith(b"-----")
        else x509.load_der_x509_csr
    )(csr)
    if not request.is_signature_valid:
        raise ValueError("Invalid CSR signature")
    return request


def bind_chain(certs, request):
    """Check the public key and issuer links without inferring trust."""
    if not 1 <= len(certs) <= 64 or len(set(certs)) != len(certs):
        raise ValueError("Invalid certificate set")
    # This binds the response to the request. It does not grant trust.
    matches = [c for c in certs if c.public_key() == request.public_key()]
    if len(matches) != 1:
        raise ValueError("Expected one certificate for the requested key")
    leaf = matches[0]
    try:
        if leaf.extensions.get_extension_for_class(
            x509.BasicConstraints
        ).value.ca:
            raise ValueError("Unexpected CA certificate")
    except x509.ExtensionNotFound:
        pass
    chain = [leaf]
    remaining = set(certs) - {leaf}
    while remaining:
        parents = [c for c in remaining if c.subject == chain[-1].issuer]
        if len(parents) != 1:
            raise ValueError("Ambiguous or unrelated issuer")
        issuer = parents[0]
        if not issuer.extensions.get_extension_for_class(
            x509.BasicConstraints
        ).value.ca:
            raise ValueError("Issuer is not a CA")
        chain[-1].verify_directly_issued_by(issuer)
        chain.append(issuer)
        remaining.remove(issuer)
    return tuple(c.public_bytes(Encoding.DER) for c in chain)
