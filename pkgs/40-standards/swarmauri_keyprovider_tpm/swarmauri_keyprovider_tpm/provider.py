"""Use pre-provisioned Windows Platform Crypto Provider RSA keys."""

import asyncio
import base64
import ctypes as c
import hashlib
import os
import struct
from contextlib import contextmanager
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
from swarmauri_base.crypto.errors import PermissionDenied

P, D, W = c.c_void_p, c.c_uint32, c.c_wchar_p
SILENT = 64
PSS = 8


class Padding(c.Structure):
    _fields_ = [("algorithm", W), ("salt_length", D)]


@contextmanager
def platform_key(name):
    if os.name != "nt":
        raise OSError("Windows CNG required")
    if not name or "\0" in name:
        raise ValueError("Invalid key name")
    lib = c.WinDLL("ncrypt.dll", winmode=0x800)

    def call(operation, types, *args):
        status = c.WINFUNCTYPE(c.c_int32, *types)((operation, lib))(*args)
        if status:
            raise OSError(status, operation)

    provider = P()
    handle = P()
    call(
        "NCryptOpenStorageProvider",
        (P, W, D),
        c.byref(provider),
        "Microsoft Platform Crypto Provider",
        0,
    )
    try:
        call(
            "NCryptOpenKey",
            (P, P, W, D, D),
            provider,
            c.byref(handle),
            name,
            0,
            SILENT,
        )
        try:
            policy = D()
            size = D()
            call(
                "NCryptGetProperty",
                (P, W, P, D, P, D),
                handle,
                "Export Policy",
                c.byref(policy),
                4,
                c.byref(size),
                SILENT,
            )
            if size.value != 4 or policy.value:
                raise PermissionDenied("Require non-exportable key")
            yield call, handle
        finally:
            call("NCryptFreeObject", (P,), handle)
    finally:
        call("NCryptFreeObject", (P,), provider)


def public_blob(call, handle):
    data = c.create_string_buffer(4096)
    n = D()
    call(
        "NCryptExportKey",
        (P, P, W, P, P, D, P, D),
        handle,
        None,
        "RSAPUBLICBLOB",
        None,
        data,
        len(data),
        c.byref(n),
        SILENT,
    )
    raw = data.raw[: n.value]
    magic, bits, e, m, p, q = struct.unpack("<4s5I", raw[:24])
    if (
        magic != b"RSA1"
        or bits < 2048
        or bits != 8 * m
        or not e
        or p
        or q
        or len(raw) != 24 + e + m
    ):
        raise ValueError("Expected RSA public key")
    return raw


def operate(name, payload=None):
    with platform_key(name) as (call, handle):
        raw = public_blob(call, handle)
        if payload is None:
            return raw
        digest = hashlib.sha256(payload).digest()
        padding = Padding("SHA256", 32)
        out = c.create_string_buffer(4096)
        size = D()
        call(
            "NCryptSignHash",
            (P, P, P, D, P, D, P, D),
            handle,
            c.byref(padding),
            digest,
            32,
            out,
            len(out),
            c.byref(size),
            SILENT | PSS,
        )
        return out.raw[: size.value]


def b64(raw):
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


@ComponentBase.register_type(KeyProviderBase, "TpmKeyProvider")
class TpmKeyProvider(KeyProviderBase):
    type: Literal["TpmKeyProvider"] = "TpmKeyProvider"
    keys: dict[str, dict[int, str]] = {}

    def supports(self):
        return {"sign": ("PS256",), "public": ("RSAPUBLICBLOB", "JWK")}

    def _resolve(self, kid, version):
        versions = self.keys[kid]
        if version is None:
            version = max(versions)
        return version, versions[version]

    async def list_versions(self, kid):
        return tuple(sorted(self.keys[kid]))

    async def get_key(self, kid, version=None, *, include_secret=False):
        if include_secret:
            raise PermissionDenied("TPM key export denied")
        version, name = self._resolve(kid, version)
        blob = await asyncio.to_thread(operate, name)
        return KeyRef(
            kid,
            version,
            KeyType.RSA,
            (KeyUse.SIGN, KeyUse.VERIFY),
            ExportPolicy.PUBLIC_ONLY,
            uri=f"tpm://platform/{kid}/{version}",
            public=blob,
        )

    async def sign_bytes(self, kid, payload, *, version=None):
        if not isinstance(payload, bytes):
            raise TypeError("bytes required")
        _, name = self._resolve(kid, version)
        return await asyncio.to_thread(operate, name, payload)

    async def get_public_jwk(self, kid, version=None):
        key = await self.get_key(kid, version)
        raw = key.public
        end = 24 + int.from_bytes(raw[8:12], "little")
        return dict(
            kty="RSA",
            alg="PS256",
            kid=kid,
            e=b64(raw[24:end]),
            n=b64(raw[end:]),
        )

    async def jwks(self, *, prefix_kids=None):
        return {
            "keys": [
                await self.get_public_jwk(k)
                for k in self.keys
                if not prefix_kids or k.startswith(prefix_kids)
            ]
        }

    async def _unsupported(self, *args, **kwargs):
        raise NotImplementedError(
            "Only public lookup and PS256 signing are enabled"
        )

    create_key = import_key = rotate_key = destroy_key = random_bytes = (
        hkdf
    ) = _unsupported
