"""OpenSSH ssh-mldsa44-ed25519 with two independent private seeds."""

from hashlib import sha512
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric import ed25519, mldsa

SSH_SIGNATURE = "ssh-mldsa44-ed25519"
ALIASES = (SSH_SIGNATURE, "mldsa44-ed25519")
_LABEL = b"COMPSIG-MLDSA44-Ed25519-SHA512"


def _message(data: bytes) -> bytes:
    # The SSH context is empty. The ML-DSA context is the composite label.
    return (
        b"CompositeAlgorithmSignatures2025"
        + _LABEL
        + b"\x00"
        + sha512(data).digest()
    )


def generate() -> tuple[bytes, bytes]:
    """Return (raw public key, private seeds) in ML-DSA then Ed25519 order."""
    pq = mldsa.MLDSA44PrivateKey.generate()
    ed = ed25519.Ed25519PrivateKey.generate()
    return (
        pq.public_key().public_bytes_raw()
        + ed.public_key().public_bytes_raw(),
        pq.private_bytes_raw() + ed.private_bytes_raw(),
    )


def sign(secret: bytes, data: bytes) -> bytes:
    if len(secret) != 64:
        raise ValueError("expected two 32-byte seeds")
    message = _message(data)
    pq = mldsa.MLDSA44PrivateKey.from_seed_bytes(secret[:32])
    ed = ed25519.Ed25519PrivateKey.from_private_bytes(secret[32:])
    return pq.sign(message, _LABEL) + ed.sign(message)


def verify(public: bytes, data: bytes, signature: bytes) -> bool:
    if len(public) != 1344 or len(signature) != 2484:
        return False
    message = _message(data)
    try:
        mldsa.MLDSA44PublicKey.from_public_bytes(public[:1312]).verify(
            signature[:2420], message, _LABEL
        )
        ed25519.Ed25519PublicKey.from_public_bytes(public[1312:]).verify(
            signature[2420:], message
        )
    except (ValueError, InvalidSignature):
        return False
    return True


def _frame(value: bytes) -> bytes:
    return len(value).to_bytes(4, "big") + value


def public_blob(public: bytes) -> bytes:
    if len(public) != 1344:
        raise ValueError("invalid composite key length")
    return _frame(SSH_SIGNATURE.encode()) + _frame(public)


def sign_blob(secret: bytes, data: bytes) -> bytes:
    return _frame(SSH_SIGNATURE.encode()) + _frame(sign(secret, data))


def verify_blob(key: bytes, data: bytes, blob: bytes) -> bool:
    name = _frame(SSH_SIGNATURE.encode())
    return (
        key == name + _frame(key[-1344:])
        and blob == name + _frame(blob[-2484:])
        and verify(key[-1344:], data, blob[-2484:])
    )
