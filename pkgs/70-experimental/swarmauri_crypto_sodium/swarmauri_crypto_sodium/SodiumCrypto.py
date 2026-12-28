"""Libsodium-backed crypto provider (no PyNaCl).

Implements the ICrypto contract using:
- XChaCha20-Poly1305-IETF for symmetric AEAD
- X25519 sealed boxes for:
    - sealing/unsealing data (X25519-SEALEDBOX)
    - wrapping/unwrapping DEKs (X25519-SEAL-WRAP)
- encrypt_for_many:
    - sealed-style (enc_alg="X25519-SEALEDBOX")
    - KEM+AEAD with XCHACHA20-POLY1305 and X25519-SEAL-WRAP

This implementation calls libsodium via ctypes and does not depend on PyNaCl.
"""

from __future__ import annotations

import os
import secrets
import sys
from pathlib import Path
from ctypes import (
    CDLL,
    POINTER,
    byref,
    c_int,
    c_ubyte,
    c_ulonglong,
)
from functools import lru_cache
from typing import Any, Dict, Iterable, Literal, Optional

from swarmauri_core.crypto import IAEADCiphertext, ICryptoKeyRef, IWrappedKey
from swarmauri_standard.records.crypto import (
    AEADCiphertext,
    CryptoKeyRef,
    WrappedKey,
)
from swarmauri_core.crypto.types import Alg
from swarmauri_base.crypto.errors import IntegrityError, UnsupportedAlgorithm
from swarmauri_mrerecords_default import MultiRecipientEnvelope, RecipientInfo
from swarmauri_base.crypto.enums import (
    KeyType,
    KeyUse,
    ExportPolicy,
)  # re-export for tests
from swarmauri_base.crypto.CryptoBase import CryptoBase

# ---------- libsodium constants ----------
_XCHACHA_KEYBYTES = 32
_XCHACHA_NPUBBYTES = 24
_XCHACHA_ABYTES = 16

_CRYPTO_BOX_PUBLICKEYBYTES = 32
_CRYPTO_BOX_SECRETKEYBYTES = 32
_CRYPTO_BOX_SEALBYTES = 48  # 32 (pk) + 16 (mac)
_AEAD_DEFAULT = "XCHACHA20-POLY1305"
_SEAL_ALG = "X25519-SEALEDBOX"
_WRAP_ALG = "X25519-SEAL-WRAP"


# ---------- libsodium loader ----------
def _load_libsodium() -> CDLL:
    name = (
        "libsodium.dll"
        if sys.platform == "win32"
        else "libsodium.dylib"
        if sys.platform == "darwin"
        else "libsodium.so"
    )
    bundled = Path(__file__).with_name(name)
    if bundled.is_file():
        return CDLL(str(bundled))

    # First try to use bundled extension module
    try:
        import _sodium_loader

        # Initialize the bundled libsodium
        _sodium_loader.init_sodium()

        # Try to get the library path from the extension module
        try:
            lib_path = _sodium_loader.get_library_path()
            return CDLL(lib_path)
        except Exception:
            # Fall back to loading from global namespace
            return CDLL(None)

    except ImportError:
        pass  # Fall back to system libsodium loading
    except Exception as e:
        # If bundled loading fails, continue to system loading
        import warnings

        warnings.warn(
            "Failed to load bundled libsodium: "
            f"{e}, falling back to system libsodium"
        )

    # Existing environment variable check
    env = os.environ.get("LIBSODIUM_PATH")
    if env and os.path.exists(env):
        return CDLL(env)

    # Try system-installed libsodium
    names: list[str]
    if sys.platform.startswith("linux"):
        names = ["libsodium.so.23", "libsodium.so"]
    elif sys.platform == "darwin":
        names = [
            "libsodium.23.dylib",
            "libsodium.dylib",
            "lib/libsodium.dylib",
        ]
    elif sys.platform.startswith("win"):
        names = ["libsodium.dll", "sodium.dll"]
    else:
        names = []
    for n in names:
        try:
            return CDLL(n)
        except OSError:
            continue
    raise RuntimeError(
        "Could not load libsodium. Install swarmauri_crypto_sodium with "
        "bundled libsodium, "
        "set LIBSODIUM_PATH, or install libsodium system-wide."
    )


@lru_cache(maxsize=1)
def _sodium() -> CDLL:
    lib = _load_libsodium()

    lib.sodium_init.restype = c_int
    if lib.sodium_init() < 0:
        raise RuntimeError("sodium_init failed")

    # AEAD
    lib.crypto_aead_xchacha20poly1305_ietf_encrypt.restype = c_int
    lib.crypto_aead_xchacha20poly1305_ietf_encrypt.argtypes = [
        POINTER(c_ubyte),
        POINTER(c_ulonglong),
        POINTER(c_ubyte),
        c_ulonglong,
        POINTER(c_ubyte),
        c_ulonglong,
        POINTER(c_ubyte),
        POINTER(c_ubyte),
        POINTER(c_ubyte),
    ]

    lib.crypto_aead_xchacha20poly1305_ietf_decrypt.restype = c_int
    lib.crypto_aead_xchacha20poly1305_ietf_decrypt.argtypes = [
        POINTER(c_ubyte),
        POINTER(c_ulonglong),
        POINTER(c_ubyte),
        POINTER(c_ubyte),
        c_ulonglong,
        POINTER(c_ubyte),
        c_ulonglong,
        POINTER(c_ubyte),
        POINTER(c_ubyte),
    ]

    # Sealed boxes
    lib.crypto_box_seal.restype = c_int
    lib.crypto_box_seal.argtypes = [
        POINTER(c_ubyte),
        POINTER(c_ubyte),
        c_ulonglong,
        POINTER(c_ubyte),
    ]

    lib.crypto_box_seal_open.restype = c_int
    lib.crypto_box_seal_open.argtypes = [
        POINTER(c_ubyte),
        POINTER(c_ubyte),
        c_ulonglong,
        POINTER(c_ubyte),
        POINTER(c_ubyte),
    ]

    # keypair generation helpers
    lib.crypto_box_keypair.restype = c_int
    lib.crypto_box_keypair.argtypes = [POINTER(c_ubyte), POINTER(c_ubyte)]

    return lib


# ---------- helpers ----------
def _as_ubytes(b: bytes) -> POINTER(c_ubyte):
    return (c_ubyte * len(b)).from_buffer_copy(b)


def _ensure_len(name: str, b: Optional[bytes], *sizes: int) -> bytes:
    if b is None:
        raise ValueError(f"{name} is required")
    if sizes and len(b) not in sizes:
        raise IntegrityError(
            f"{name} must be one of lengths {sizes}, got {len(b)}"
        )
    return b


def _normalize_aead_alg(alg: Any) -> Alg:
    a = (alg.value if hasattr(alg, "value") else alg) or _AEAD_DEFAULT
    if a.upper() in ("XCHACHA20_POLY1305", "XCHACHA20-POLY1305"):
        return _AEAD_DEFAULT
    return a


# =========================== Provider ===========================


class SodiumCrypto(CryptoBase):
    """Libsodium-backed provider (no PyNaCl)."""

    type: Literal["SodiumCrypto"] = "SodiumCrypto"

    # ---------------- capabilities ----------------
    def supports(self) -> Dict[str, Iterable[Alg]]:
        return {
            "encrypt": (_AEAD_DEFAULT,),
            "decrypt": (_AEAD_DEFAULT,),
            "wrap": (_WRAP_ALG,),
            "unwrap": (_WRAP_ALG,),
            "seal": (_SEAL_ALG,),
            "unseal": (_SEAL_ALG,),
        }

    # ---------------- AEAD: XChaCha20-Poly1305 ----------------
    async def encrypt(
        self,
        key: ICryptoKeyRef,
        pt: bytes,
        *,
        alg: Optional[Alg] = None,
        aad: Optional[bytes] = None,
        nonce: Optional[bytes] = None,
    ) -> IAEADCiphertext:
        alg = _normalize_aead_alg(alg)
        if alg != _AEAD_DEFAULT:
            raise UnsupportedAlgorithm(f"Unsupported AEAD algorithm: {alg}")

        k = _ensure_len("AEAD key.material", key.material, _XCHACHA_KEYBYTES)
        npub = nonce or secrets.token_bytes(_XCHACHA_NPUBBYTES)
        if len(npub) != _XCHACHA_NPUBBYTES:
            raise IntegrityError(f"nonce must be {_XCHACHA_NPUBBYTES} bytes")

        ad = aad or b""
        m = pt

        c_len = len(m) + _XCHACHA_ABYTES
        c_buf = (c_ubyte * (c_len))()
        c_len_out = c_ulonglong(0)

        rc = _sodium().crypto_aead_xchacha20poly1305_ietf_encrypt(
            c_buf,
            byref(c_len_out),
            _as_ubytes(m),
            c_ulonglong(len(m)),
            _as_ubytes(ad),
            c_ulonglong(len(ad)),
            None,
            _as_ubytes(npub),
            _as_ubytes(k),
        )
        if rc != 0:
            raise IntegrityError("AEAD encrypt failed")

        c = bytes(c_buf)[: c_len_out.value]
        ct, tag = c[:-_XCHACHA_ABYTES], c[-_XCHACHA_ABYTES:]

        return AEADCiphertext(
            kid=key.kid,
            version=key.version,
            alg=_AEAD_DEFAULT,
            nonce=npub,
            ct=ct,
            tag=tag,
            aad=ad if ad else None,
        )

    async def decrypt(
        self,
        key: ICryptoKeyRef,
        ct: IAEADCiphertext,
        *,
        aad: Optional[bytes] = None,
    ) -> bytes:
        if _normalize_aead_alg(ct.alg) != _AEAD_DEFAULT:
            raise UnsupportedAlgorithm(f"Unsupported AEAD algorithm: {ct.alg}")

        k = _ensure_len("AEAD key.material", key.material, _XCHACHA_KEYBYTES)
        if len(ct.nonce) != _XCHACHA_NPUBBYTES:
            raise IntegrityError(f"nonce must be {_XCHACHA_NPUBBYTES} bytes")

        ad = aad if aad is not None else (ct.aad or b"")
        blob = ct.ct + ct.tag

        m_buf = (c_ubyte * len(blob))()
        m_len_out = c_ulonglong(0)

        rc = _sodium().crypto_aead_xchacha20poly1305_ietf_decrypt(
            m_buf,
            byref(m_len_out),
            None,
            _as_ubytes(blob),
            c_ulonglong(len(blob)),
            _as_ubytes(ad),
            c_ulonglong(len(ad)),
            _as_ubytes(ct.nonce),
            _as_ubytes(k),
        )
        if rc != 0:
            raise IntegrityError("AEAD decrypt failed (auth?)")

        return bytes(m_buf)[: m_len_out.value]

    # ---------------- wrap / unwrap using sealed box ----------------
    async def wrap(
        self,
        kek: ICryptoKeyRef,
        *,
        dek: Optional[bytes] = None,
        wrap_alg: Optional[Alg] = None,
        nonce: Optional[bytes] = None,
    ) -> IWrappedKey:
        wrap_alg = (wrap_alg or _WRAP_ALG).upper()
        if wrap_alg != _WRAP_ALG:
            raise UnsupportedAlgorithm(f"Unsupported wrap_alg: {wrap_alg}")
        pk = _ensure_len(
            "X25519 key.public",
            kek.public,
            _CRYPTO_BOX_PUBLICKEYBYTES,
        )
        dek = dek or secrets.token_bytes(_XCHACHA_KEYBYTES)
        c_buf = (c_ubyte * (len(dek) + _CRYPTO_BOX_SEALBYTES))()
        rc = _sodium().crypto_box_seal(
            c_buf,
            _as_ubytes(dek),
            c_ulonglong(len(dek)),
            _as_ubytes(pk),
        )
        if rc != 0:
            raise IntegrityError("wrap failed")
        return WrappedKey(
            kek_kid=kek.kid,
            kek_version=kek.version,
            wrap_alg=_WRAP_ALG,
            wrapped=bytes(c_buf),
            nonce=None,  # X25519 sealed boxes don't use explicit nonces
        )

    async def unwrap(self, kek: ICryptoKeyRef, wrapped: IWrappedKey) -> bytes:
        if wrapped.wrap_alg != _WRAP_ALG:
            raise UnsupportedAlgorithm(
                f"Unsupported wrap_alg: {wrapped.wrap_alg}"
            )
        pk = _ensure_len(
            "X25519 key.public",
            kek.public,
            _CRYPTO_BOX_PUBLICKEYBYTES,
        )
        sk = _ensure_len(
            "X25519 key.material",
            kek.material,
            _CRYPTO_BOX_SECRETKEYBYTES,
        )
        m_len = len(wrapped.wrapped) - _CRYPTO_BOX_SEALBYTES
        m_buf = (c_ubyte * (m_len))()
        rc = _sodium().crypto_box_seal_open(
            m_buf,
            _as_ubytes(wrapped.wrapped),
            c_ulonglong(len(wrapped.wrapped)),
            _as_ubytes(pk),
            _as_ubytes(sk),
        )
        if rc != 0:
            raise IntegrityError("unwrap failed")
        return bytes(m_buf)[:m_len]

    # ---------------- seal / unseal data using sealed boxes ----------------
    async def seal(
        self,
        recipient: ICryptoKeyRef,
        pt: bytes,
        *,
        alg: Optional[Alg] = _SEAL_ALG,
    ) -> bytes:
        if alg != _SEAL_ALG:
            raise UnsupportedAlgorithm(f"Unsupported seal alg: {alg}")
        pk = _ensure_len(
            "X25519 key.public",
            recipient.public,
            _CRYPTO_BOX_PUBLICKEYBYTES,
        )
        c_buf = (c_ubyte * (len(pt) + _CRYPTO_BOX_SEALBYTES))()
        rc = _sodium().crypto_box_seal(
            c_buf,
            _as_ubytes(pt),
            c_ulonglong(len(pt)),
            _as_ubytes(pk),
        )
        if rc != 0:
            raise IntegrityError("seal failed")
        return bytes(c_buf)

    async def unseal(
        self,
        recipient_priv: ICryptoKeyRef,
        sealed: bytes,
        *,
        alg: Optional[Alg] = _SEAL_ALG,
    ) -> bytes:
        if alg != _SEAL_ALG:
            raise UnsupportedAlgorithm(f"Unsupported seal alg: {alg}")
        pk = _ensure_len(
            "X25519 key.public",
            recipient_priv.public,
            _CRYPTO_BOX_PUBLICKEYBYTES,
        )
        sk = _ensure_len(
            "X25519 key.material",
            recipient_priv.material,
            _CRYPTO_BOX_SECRETKEYBYTES,
        )
        m_len = len(sealed) - _CRYPTO_BOX_SEALBYTES
        m_buf = (c_ubyte * (m_len))()
        rc = _sodium().crypto_box_seal_open(
            m_buf,
            _as_ubytes(sealed),
            c_ulonglong(len(sealed)),
            _as_ubytes(pk),
            _as_ubytes(sk),
        )
        if rc != 0:
            raise IntegrityError("unseal failed")
        return bytes(m_buf)[:m_len]

    # ---------------- hybrid encrypt-for-many ----------------
    async def encrypt_for_many(
        self,
        recipients: Iterable[ICryptoKeyRef],
        pt: bytes,
        *,
        enc_alg: Optional[Alg] = None,
        recipient_wrap_alg: Optional[Alg] = None,
        aad: Optional[bytes] = None,
        nonce: Optional[bytes] = None,
    ) -> MultiRecipientEnvelope:
        # sealed-style variant
        if enc_alg == _SEAL_ALG:
            infos: list[RecipientInfo] = []
            for r in recipients:
                sealed = await self.seal(r, pt)
                infos.append(
                    RecipientInfo(
                        kid=r.kid,
                        version=r.version,
                        wrap_alg=_SEAL_ALG,
                        wrapped_key=sealed,
                        nonce=None,
                    )
                )
            return MultiRecipientEnvelope(
                enc_alg=_SEAL_ALG,
                nonce=b"",
                ct=b"",
                tag=b"",
                recipients=tuple(infos),
                aad=None,
            )

        # KEM+AEAD variant
        enc_alg = _normalize_aead_alg(enc_alg)
        if enc_alg != _AEAD_DEFAULT:
            raise UnsupportedAlgorithm(f"Unsupported enc_alg: {enc_alg}")
        wrap_alg = (recipient_wrap_alg or _WRAP_ALG).upper()
        if wrap_alg != _WRAP_ALG:
            raise UnsupportedAlgorithm(f"Unsupported wrap_alg: {wrap_alg}")

        k = secrets.token_bytes(_XCHACHA_KEYBYTES)
        npub = nonce or secrets.token_bytes(_XCHACHA_NPUBBYTES)
        aead_ct = await self.encrypt(
            CryptoKeyRef(
                kid="cek",
                version=1,
                key_type=KeyType.SYMMETRIC,
                uses=(KeyUse.ENCRYPT, KeyUse.DECRYPT),
                export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
                material=k,
            ),
            pt,
            alg=_AEAD_DEFAULT,
            aad=aad,
            nonce=npub,
        )

        infos = []
        for r in recipients:
            wrapped = await self.wrap(r, dek=k, wrap_alg=_WRAP_ALG)
            infos.append(
                RecipientInfo(
                    kid=r.kid,
                    version=r.version,
                    wrap_alg=_WRAP_ALG,
                    wrapped_key=wrapped.wrapped,
                    nonce=None,
                )
            )

        return MultiRecipientEnvelope(
            enc_alg=_AEAD_DEFAULT,
            nonce=aead_ct.nonce,
            ct=aead_ct.ct,
            tag=aead_ct.tag,
            recipients=tuple(infos),
            aad=aad,
        )

    # Signing / verification are not implemented yet.
    async def sign(
        self,
        key: ICryptoKeyRef,
        message: bytes,
        *,
        alg: Optional[Alg] = None,
    ) -> bytes:
        """Sign a message (not yet implemented in this provider)."""
        raise UnsupportedAlgorithm(
            "Digital signatures not yet implemented in SodiumCrypto"
        )

    async def verify(
        self,
        key: ICryptoKeyRef,
        message: bytes,
        signature: bytes,
        *,
        alg: Optional[Alg] = None,
    ) -> bool:
        """Verify a signature (not yet implemented in this provider)."""
        raise UnsupportedAlgorithm(
            "Digital signature verification not yet implemented in "
            "SodiumCrypto"
        )
