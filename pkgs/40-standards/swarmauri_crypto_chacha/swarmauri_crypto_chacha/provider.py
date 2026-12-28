"""ChaCha20-Poly1305 with optional native libsodium XChaCha support."""

import ctypes as c
from ctypes.util import find_library
from functools import lru_cache
from pathlib import Path
import os
from typing import Literal, ClassVar
from swarmauri_crypto_openssl import OpenSslCrypto
from swarmauri_base.crypto.errors import UnsupportedAlgorithm
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.CryptoBase import CryptoBase


@lru_cache
def sodium():
    path = os.getenv("SWARMAURI_LIBSODIUM")
    if path and not Path(path).is_absolute():
        raise ValueError("libsodium must be an absolute path")
    if not path and os.name != "nt":
        path = find_library("sodium")
    if not path:
        return None
    lib = c.CDLL(path)
    if lib.sodium_init() < 0:
        raise RuntimeError("sodium_init failed")
    p, u = c.c_void_p, c.c_ulonglong
    lib.crypto_aead_xchacha20poly1305_ietf_encrypt.argtypes = [
        p,
        p,
        p,
        u,
        p,
        u,
        p,
        p,
        p,
    ]
    lib.crypto_aead_xchacha20poly1305_ietf_decrypt.argtypes = [
        p,
        p,
        p,
        p,
        u,
        p,
        u,
        p,
        p,
    ]
    return lib


@ComponentBase.register_type(CryptoBase, "ChaChaCrypto")
class ChaChaCrypto(OpenSslCrypto):
    type: Literal["ChaChaCrypto"] = "ChaChaCrypto"
    algorithms: ClassVar[tuple[str, ...]] = (
        "ChaCha20-Poly1305",
        "XChaCha20-Poly1305",
    )

    def _kem_alg(self, key, use, alg):
        raise UnsupportedAlgorithm("Symmetric provider does not support KEM")

    def supports(self):
        algorithms = self.algorithms if sodium() else self.algorithms[:1]
        return {
            op: algorithms for op in ("encrypt", "decrypt", "wrap", "unwrap")
        }

    def _cipher(self, alg, key, nonce, data, aad, tag=None):
        if alg == self.algorithms[0]:
            return super()._cipher(alg, key, nonce, data, aad, tag)
        lib = sodium()
        if not lib:
            raise RuntimeError("XChaCha requires libsodium")
        if (
            not all(isinstance(x, bytes) for x in (nonce, data, aad))
            or len(nonce) != 24
        ):
            raise ValueError("Invalid XChaCha input")
        out = c.create_string_buffer(len(data) + 16)
        size = c.c_ulonglong()
        if tag is None:
            if lib.crypto_aead_xchacha20poly1305_ietf_encrypt(
                out,
                c.byref(size),
                data,
                len(data),
                aad,
                len(aad),
                None,
                nonce,
                key,
            ):
                raise ValueError("Encryption failed")
            return out.raw[:-16], out.raw[-16:]
        if len(tag) != 16 or lib.crypto_aead_xchacha20poly1305_ietf_decrypt(
            out,
            c.byref(size),
            None,
            data + tag,
            len(data) + 16,
            aad,
            len(aad),
            nonce,
            key,
        ):
            raise ValueError("Authentication failed")
        return out.raw[: size.value]
