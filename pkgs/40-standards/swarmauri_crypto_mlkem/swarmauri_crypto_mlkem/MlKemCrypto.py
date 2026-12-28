"""FIPS 203 encapsulation and project-specific authenticated envelopes."""

import os
from typing import Literal

from cryptography.exceptions import InvalidTag
from .parameters import SIZES, available, encapsulate, decapsulate
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.hashes import SHA256
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.CryptoBase import CryptoBase
from swarmauri_base.crypto.errors import (
    IntegrityError,
    PermissionDenied,
    UnsupportedAlgorithm,
)
from swarmauri_base.crypto.enums import KeyType, KeyUse
from swarmauri_core.crypto import ICryptoKeyRef, IWrappedKey
from swarmauri_standard.records.crypto import WrappedKey

_SUFFIX = "+HKDF-SHA256+A256GCM"


def _select(key, alg, envelope=False):
    tag = (key.tags or {}).get("alg")
    suffix = _SUFFIX if envelope else ""
    name = (
        alg.removesuffix(suffix)
        if isinstance(alg, str)
        else tag or "ML-KEM-768"
    )
    if (
        name not in SIZES
        or (tag and tag != name)
        or (alg is not None and alg != name + suffix)
    ):
        raise UnsupportedAlgorithm(str(alg))
    return name


def _check(
    key: ICryptoKeyRef, use: KeyUse, alg: str | None, expected: str
) -> bytes:
    if alg is not None and alg != expected:
        raise UnsupportedAlgorithm(alg)
    if key.key_type != KeyType.MLKEM:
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


def _cipher(name, secret: bytes, purpose: bytes) -> AESGCM:
    info = (name + _SUFFIX).encode() + b"/v1/" + purpose
    return AESGCM(HKDF(SHA256(), 32, None, info).derive(secret))


def _seal(name, public: bytes, data: bytes, purpose: bytes) -> bytes:
    secret, ct = encapsulate(name, public)
    nonce = os.urandom(12)
    return ct + nonce + _cipher(name, secret, purpose).encrypt(nonce, data, ct)


def _open(name, private: bytes, blob: bytes, purpose: bytes) -> bytes:
    if len(blob) < SIZES[name] + 12 + 16:
        raise IntegrityError("Truncated ML-KEM envelope")
    ct, body = blob[: SIZES[name]], blob[SIZES[name] :]
    secret = decapsulate(name, private, ct)
    try:
        return _cipher(name, secret, purpose).decrypt(body[:12], body[12:], ct)
    except InvalidTag as exc:
        raise IntegrityError("ML-KEM envelope authentication failed") from exc


@ComponentBase.register_type(CryptoBase, "MlKemCrypto")
class MlKemCrypto(CryptoBase):
    """Use raw public keys and private seeds from cryptography."""

    type: Literal["MlKemCrypto"] = "MlKemCrypto"

    def supports(self):
        names = tuple(x.value for x in available())
        return {
            op: names
            if op in ("encaps", "decaps")
            else tuple(x + _SUFFIX for x in names)
            for op in ("encaps", "decaps", "seal", "unseal", "wrap", "unwrap")
        }

    async def encaps(
        self, recipient: ICryptoKeyRef, *, alg=None
    ) -> tuple[bytes, bytes]:
        name = _select(recipient, alg)
        raw = _check(recipient, KeyUse.ENCAPS, alg, name)
        return encapsulate(name, raw)

    async def decaps(
        self,
        recipient_priv: ICryptoKeyRef,
        encapsulated_key: bytes,
        *,
        alg=None,
    ) -> bytes:
        name = _select(recipient_priv, alg)
        raw = _check(recipient_priv, KeyUse.DECAPS, alg, name)
        return decapsulate(name, raw, encapsulated_key)

    async def seal(
        self, recipient: ICryptoKeyRef, pt: bytes, *, alg=None
    ) -> bytes:
        name = _select(recipient, alg, True)
        return _seal(
            name,
            _check(recipient, KeyUse.ENCRYPT, alg, name + _SUFFIX),
            pt,
            b"seal",
        )

    async def unseal(
        self, recipient_priv: ICryptoKeyRef, sealed: bytes, *, alg=None
    ) -> bytes:
        name = _select(recipient_priv, alg, True)
        return _open(
            name,
            _check(recipient_priv, KeyUse.DECRYPT, alg, name + _SUFFIX),
            sealed,
            b"seal",
        )

    async def wrap(
        self, kek: ICryptoKeyRef, *, dek=None, wrap_alg=None, nonce=None
    ) -> IWrappedKey:
        name = _select(kek, wrap_alg, True)
        raw = _check(kek, KeyUse.WRAP, wrap_alg, name + _SUFFIX)
        if not dek or nonce is not None:
            raise ValueError("Supply a nonempty DEK and omit nonce")
        return WrappedKey(
            kek.kid,
            kek.version,
            name + _SUFFIX,
            _seal(name, raw, dek, b"wrap"),
        )

    async def unwrap(self, kek: ICryptoKeyRef, wrapped: IWrappedKey) -> bytes:
        name = _select(kek, wrapped.wrap_alg, True)
        raw = _check(kek, KeyUse.UNWRAP, wrapped.wrap_alg, name + _SUFFIX)
        if (wrapped.kek_kid, wrapped.kek_version) != (kek.kid, kek.version):
            raise IntegrityError("Unexpected wrapping key")
        return _open(name, raw, wrapped.wrapped, b"wrap")
