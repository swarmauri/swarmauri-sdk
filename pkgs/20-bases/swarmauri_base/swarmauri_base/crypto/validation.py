"""Shared input validation for crypto implementations."""

from swarmauri_base.crypto.errors import IntegrityError


def validate_aes_gcm_nonce(nonce: bytes) -> None:
    if len(nonce) != 12:
        raise IntegrityError("AES-GCM nonce must be 12 bytes")


def validate_nonempty(b: bytes, name: str) -> None:
    if not isinstance(b, (bytes, bytearray)) or len(b) == 0:
        raise IntegrityError(f"{name} must be non-empty bytes")
