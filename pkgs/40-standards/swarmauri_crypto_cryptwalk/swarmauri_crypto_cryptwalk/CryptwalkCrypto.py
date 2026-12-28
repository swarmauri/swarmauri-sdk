from typing import Literal

from pydantic import ConfigDict, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.CryptoBase import CryptoBase
from swarmauri_core.crypto.types import (
    AEADCiphertext,
    WrappedKey,
)


@ComponentBase.register_model()
class CryptwalkCrypto(CryptoBase):
    type: Literal["CryptwalkCrypto"] = "CryptwalkCrypto"
    model_config = ConfigDict(extra="forbid")
    _client: object = PrivateAttr(default=None)

    def __init__(self, *, client=None, **data):
        super().__init__(**data)
        self._client = client

    @property
    def client(self):
        if self._client is None:
            raise RuntimeError("inject a Cryptwalk LocalInventory")
        return self._client

    def supports(self):
        return {
            op: ("AES256_GCM", "CHACHA20_POLY1305")
            for op in ("encrypt", "decrypt", "wrap", "unwrap")
        }

    def _algorithm(self, key, alg=None, nonce=None):
        m = self.client.get(key.kid, key.version)
        if (
            m.algorithm not in self.supports()["encrypt"]
            or alg not in (None, m.algorithm)
            or nonce is not None
        ):
            raise ValueError("incompatible algorithm or external nonce")
        return m.algorithm

    async def encrypt(self, key, pt, *, alg=None, aad=None, nonce=None):
        alg = self._algorithm(key, alg, nonce)
        iv, p = self.client.seal(key.kid, key.version, pt, aad or b"")
        return AEADCiphertext(
            key.kid, key.version, alg, iv, p[:-16], p[-16:], aad
        )

    async def decrypt(self, key, ct, *, aad=None):
        if (key.kid, key.version) != (ct.kid, ct.version) or len(ct.tag) != 16:
            raise ValueError("mismatched packet")
        self._algorithm(key, ct.alg)
        return self.client.open(
            key.kid,
            key.version,
            ct.nonce,
            ct.ct + ct.tag,
            ct.aad if aad is None and ct.aad else aad or b"",
        )

    async def wrap(
        self, kek, *, dek=None, wrap_alg=None, nonce=None, aad=None
    ):
        alg = self._algorithm(kek, wrap_alg, nonce)
        if dek is None:
            raise ValueError("explicit DEK required")
        iv, p = self.client.seal(
            kek.kid, kek.version, dek, aad or b"", wrapping=True
        )
        return WrappedKey(kek.kid, kek.version, alg, p[:-16], iv, p[-16:])

    async def unwrap(self, kek, wrapped, *, aad=None):
        if (
            (kek.kid, kek.version) != (wrapped.kek_kid, wrapped.kek_version)
            or not wrapped.tag
            or len(wrapped.tag) != 16
        ):
            raise ValueError("invalid wrapped key")
        self._algorithm(kek, wrapped.wrap_alg)
        return self.client.open(
            kek.kid,
            kek.version,
            wrapped.nonce,
            wrapped.wrapped + wrapped.tag,
            aad or b"",
            wrapping=True,
        )
