"""OpenSSL EVP authenticated encryption for SDK KeyRef objects."""

import json
import secrets
from typing import ClassVar, Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.CryptoBase import CryptoBase
from swarmauri_standard.records.crypto import AEADCiphertext, WrappedKey
from swarmauri_base.crypto.enums import KeyType, KeyUse
from swarmauri_base.crypto.errors import (
    PermissionDenied,
    UnsupportedAlgorithm,
    IntegrityError,
)
from .native import aead, available_kems, kem, kem_der


@ComponentBase.register_type(CryptoBase, "OpenSslCrypto")
class OpenSslCrypto(CryptoBase):
    type: Literal["OpenSslCrypto"] = "OpenSslCrypto"
    algorithms: ClassVar[tuple[str, ...]] = (
        "AES-256-GCM",
        "ChaCha20-Poly1305",
    )

    async def encaps(self, recipient, *, alg=None):
        alg = self._kem_alg(recipient, KeyUse.ENCAPS, alg)
        return kem(kem_der(alg, recipient.public), alg=alg)

    async def decaps(self, recipient_priv, encapsulated_key, *, alg=None):
        alg = self._kem_alg(recipient_priv, KeyUse.DECAPS, alg)
        if not isinstance(encapsulated_key, bytes):
            raise ValueError("Expected ciphertext")
        return kem(
            kem_der(alg, recipient_priv.material, private=True),
            encapsulated_key,
            alg=alg,
        )

    def _kem_alg(self, key, use, alg):
        tagged = (key.tags or {}).get("alg")
        chosen = alg or tagged or "ML-KEM-768"
        if chosen not in available_kems() or tagged and tagged != chosen:
            raise UnsupportedAlgorithm(chosen)
        if key.key_type != KeyType.MLKEM or use not in key.uses:
            raise PermissionDenied(use.value)
        return chosen

    def supports(self):
        return {"encaps": available_kems(), "decaps": available_kems()} | {
            op: self.algorithms
            for op in ("encrypt", "decrypt", "wrap", "unwrap")
        }

    def _check(self, key, usage, alg):
        if alg not in self.algorithms:
            raise UnsupportedAlgorithm(str(alg))
        if usage not in key.uses or key.key_type != KeyType.SYMMETRIC:
            raise PermissionDenied(usage.value)
        if not isinstance(key.material, bytes) or len(key.material) != 32:
            raise ValueError("Expected 256-bit key")
        return key.material

    def _cipher(self, alg, key, nonce, data, aad, tag=None):
        return aead(alg, key, nonce, data, aad, tag)

    def _nonce(self, alg, nonce):
        if nonce is None:
            return secrets.token_bytes(
                24 if alg == "XChaCha20-Poly1305" else 12
            )
        return nonce

    async def encrypt(self, key, pt, *, alg=None, aad=None, nonce=None):
        alg = self.algorithms[0] if alg is None else alg
        secret = self._check(key, KeyUse.ENCRYPT, alg)
        nonce = self._nonce(alg, nonce)
        ct, tag = self._cipher(alg, secret, nonce, pt, aad or b"")
        return AEADCiphertext(key.kid, key.version, alg, nonce, ct, tag, aad)

    async def decrypt(self, key, ct, *, aad=None):
        secret = self._check(key, KeyUse.DECRYPT, ct.alg)
        if aad is not None and aad != ct.aad:
            raise IntegrityError("AAD mismatch")
        if (ct.kid, ct.version) != (key.kid, key.version) or not isinstance(
            ct.tag, bytes
        ):
            raise IntegrityError("Invalid envelope")
        try:
            return self._cipher(
                ct.alg,
                secret,
                ct.nonce,
                ct.ct,
                ct.aad or b"" if aad is None else aad,
                ct.tag,
            )
        except ValueError as exc:
            raise IntegrityError("Authentication failed") from exc

    def _context(self, key, alg):
        return json.dumps(
            ["swarmauri-wrap-v1", key.kid, key.version, alg],
            separators=(",", ":"),
        ).encode()

    async def wrap(self, kek, *, dek=None, wrap_alg=None, nonce=None):
        alg = self.algorithms[0] if wrap_alg is None else wrap_alg
        secret = self._check(kek, KeyUse.WRAP, alg)
        iv = self._nonce(alg, nonce)
        if dek is None:
            dek = secrets.token_bytes(32)
        if not dek:
            raise ValueError("Empty DEK")
        ct, tag = self._cipher(alg, secret, iv, dek, self._context(kek, alg))
        return WrappedKey(kek.kid, kek.version, alg, ct, iv, tag)

    async def unwrap(self, kek, wrapped):
        alg = wrapped.wrap_alg
        secret = self._check(kek, KeyUse.UNWRAP, alg)
        if (wrapped.kek_kid, wrapped.kek_version) != (
            kek.kid,
            kek.version,
        ) or not isinstance(wrapped.tag, bytes):
            raise IntegrityError("Invalid wrapper")
        try:
            return self._cipher(
                alg,
                secret,
                wrapped.nonce,
                wrapped.wrapped,
                self._context(kek, alg),
                wrapped.tag,
            )
        except ValueError as exc:
            raise IntegrityError("Key authentication failed") from exc
