"""ML-KEM-768 encapsulation and project-specific authenticated envelopes."""

import os
from typing import Literal

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.asymmetric.mlkem import (
    MLKEM768PrivateKey,
    MLKEM768PublicKey,
)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.hashes import SHA256
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.CryptoBase import CryptoBase
from swarmauri_core.crypto.types import (
    IntegrityError,
    KeyRef,
    KeyType,
    KeyUse,
    PermissionDenied,
    UnsupportedAlgorithm,
    WrappedKey,
)

_KEM = "ML-KEM-768"
_ENVELOPE = "ML-KEM-768+HKDF-SHA256+A256GCM"
_CT_LEN = 1088


def _check(key: KeyRef, use: KeyUse, alg: str | None, expected: str) -> bytes:
    if alg is not None and alg != expected:
        raise UnsupportedAlgorithm(alg)
    if key.type != KeyType.MLKEM:
        raise ValueError("Expected an ML-KEM key")
    if use not in key.uses:
        raise PermissionDenied(use.value)
    raw = (
        key.public
        if use in (KeyUse.WRAP, KeyUse.ENCRYPT, KeyUse.ENCAPS)
        else key.material
    )
    if not isinstance(raw, bytes):
        raise ValueError("Expected raw ML-KEM key bytes")
    return raw


def _cipher(secret: bytes, purpose: bytes) -> AESGCM:
    info = _ENVELOPE.encode() + b"/v1/" + purpose
    return AESGCM(HKDF(SHA256(), 32, None, info).derive(secret))


def _seal(public: bytes, data: bytes, purpose: bytes) -> bytes:
    secret, ct = MLKEM768PublicKey.from_public_bytes(public).encapsulate()
    nonce = os.urandom(12)
    return ct + nonce + _cipher(secret, purpose).encrypt(nonce, data, ct)


def _open(private: bytes, blob: bytes, purpose: bytes) -> bytes:
    if len(blob) < _CT_LEN + 12 + 16:
        raise IntegrityError("Truncated ML-KEM envelope")
    ct, body = blob[:_CT_LEN], blob[_CT_LEN:]
    secret = MLKEM768PrivateKey.from_seed_bytes(private).decapsulate(ct)
    try:
        return _cipher(secret, purpose).decrypt(body[:12], body[12:], ct)
    except InvalidTag as exc:
        raise IntegrityError("ML-KEM envelope authentication failed") from exc


@ComponentBase.register_type(CryptoBase, "MlKemCrypto")
class MlKemCrypto(CryptoBase):
    """Use raw public keys and private seeds from cryptography."""

    type: Literal["MlKemCrypto"] = "MlKemCrypto"

    def supports(self):
        return {
            op: (_KEM if op in ("encaps", "decaps") else _ENVELOPE,)
            for op in ("encaps", "decaps", "seal", "unseal", "wrap", "unwrap")
        }

    async def encaps(
        self, recipient: KeyRef, *, alg=None
    ) -> tuple[bytes, bytes]:
        raw = _check(recipient, KeyUse.ENCAPS, alg, _KEM)
        return MLKEM768PublicKey.from_public_bytes(raw).encapsulate()

    async def decaps(
        self, recipient_priv: KeyRef, encapsulated_key: bytes, *, alg=None
    ) -> bytes:
        raw = _check(recipient_priv, KeyUse.DECAPS, alg, _KEM)
        return MLKEM768PrivateKey.from_seed_bytes(raw).decapsulate(
            encapsulated_key
        )

    async def seal(self, recipient: KeyRef, pt: bytes, *, alg=None) -> bytes:
        return _seal(
            _check(recipient, KeyUse.ENCRYPT, alg, _ENVELOPE), pt, b"seal"
        )

    async def unseal(
        self, recipient_priv: KeyRef, sealed: bytes, *, alg=None
    ) -> bytes:
        return _open(
            _check(recipient_priv, KeyUse.DECRYPT, alg, _ENVELOPE),
            sealed,
            b"seal",
        )

    async def wrap(
        self, kek: KeyRef, *, dek=None, wrap_alg=None, nonce=None
    ) -> WrappedKey:
        raw = _check(kek, KeyUse.WRAP, wrap_alg, _ENVELOPE)
        if not dek or nonce is not None:
            raise ValueError("Supply a nonempty DEK and omit nonce")
        return WrappedKey(
            kek.kid, kek.version, _ENVELOPE, _seal(raw, dek, b"wrap")
        )

    async def unwrap(self, kek: KeyRef, wrapped: WrappedKey) -> bytes:
        raw = _check(kek, KeyUse.UNWRAP, wrapped.wrap_alg, _ENVELOPE)
        if (wrapped.kek_kid, wrapped.kek_version) != (kek.kid, kek.version):
            raise IntegrityError("Unexpected wrapping key")
        return _open(raw, wrapped.wrapped, b"wrap")
