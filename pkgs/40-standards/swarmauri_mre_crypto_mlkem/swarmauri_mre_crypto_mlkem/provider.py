"""SDK envelope with CEK rotation on removal."""

import base64
from dataclasses import replace
import hmac
import json
import secrets
from typing import ClassVar, Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.mre_crypto.MreCryptoBase import MreCryptoBase
from swarmauri_base.crypto.enums import KeyUse, KeyType, ExportPolicy
from swarmauri_cryptorecords_default import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.errors import (
    IntegrityError,
    PermissionDenied,
    UnsupportedAlgorithm,
)
from swarmauri_mrerecords_default import MultiRecipientEnvelope, RecipientInfo
from swarmauri_base.mre_crypto.enums import MreMode
from swarmauri_crypto_openssl.native import (
    aead,
    generate,
    kem,
    agree,
    kem_der,
    kem_public,
    KEM_SIZES,
    available_kems,
)

AES = "AES-256-GCM"
XPUB = bytes.fromhex("302a300506032b656e032100")
XPRIV = bytes.fromhex("302e020100300506032b656e04220420")


def enc(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def dec(data):
    return base64.b64decode(
        data + "=" * (-len(data) % 4), altchars=b"-_", validate=True
    )


def components(data, hybrid, private, alg):
    if not isinstance(data, bytes):
        raise ValueError("Expected SDK key bytes")
    x = b""
    if hybrid:
        obj = json.loads(data)
        if obj["kty"] != "X25519+ML-KEM-768":
            raise ValueError("Unexpected key type")
        x = dec(obj["x25519"]["secret" if private else "x"])
        data = dec(obj["mlkem768"]["secret" if private else "pub"])
        if len(x) != 32:
            raise ValueError("Invalid X25519 key")
    if len(data) != (64 if private else KEM_SIZES[alg][0]):
        raise ValueError("Invalid ML-KEM key")
    return data, x


def context(suite, kid, version, header):
    return (
        json.dumps([suite, kid, version], separators=(",", ":")).encode()
        + header
    )


def derive(secret, info):
    # RFC 5869 extract and one SHA-256 expansion block.
    prk = hmac.digest(bytes(32), secret, "sha256")
    return hmac.digest(prk, info + b"\x01", "sha256")


@ComponentBase.register_type(MreCryptoBase, "MlKemMreCrypto")
class MlKemMreCrypto(MreCryptoBase):
    type: Literal["MlKemMreCrypto"] = "MlKemMreCrypto"
    hybrid: ClassVar[bool] = False
    parameter_set: Literal["ML-KEM-512", "ML-KEM-768", "ML-KEM-1024"] = (
        "ML-KEM-768"
    )

    @property
    def suite(self):
        prefix = "X25519-" if self.hybrid else ""
        kem_name = self.parameter_set.replace("-", "")
        return f"SWM-{prefix}{kem_name}-HKDF-SHA256-A256GCM-v1"

    def supports(self):
        return {
            "payload": (AES,),
            "recipient": (self.suite,)
            if self.parameter_set in available_kems()
            else (),
            "modes": (MreMode.SEALED_CEK_AEAD,),
            "features": ("aad", "rewrap"),
        }

    def generate_key(self, kid, version=1):
        seed = secrets.token_bytes(64)
        public = kem_public(self.parameter_set, seed)
        if self.hybrid:
            xp, xs = generate("X25519")
            public = json.dumps(
                {
                    "kty": "X25519+ML-KEM-768",
                    "x25519": {
                        "kty": "OKP",
                        "crv": "X25519",
                        "x": enc(xp[-32:]),
                    },
                    "mlkem768": {"pub": enc(public)},
                }
            ).encode()
            seed = json.dumps(
                {
                    "kty": "X25519+ML-KEM-768",
                    "x25519": {"secret": enc(xs[-32:])},
                    "mlkem768": {"secret": enc(seed)},
                }
            ).encode()
        return KeyRef(
            kid,
            version,
            self._keytype(),
            (KeyUse.ENCAPS, KeyUse.DECAPS),
            ExportPolicy.SECRET_WHEN_ALLOWED,
            public=public,
            material=seed,
            tags={
                "alg": "X25519MLKEM768" if self.hybrid else self.parameter_set
            },
        )

    def _keytype(self):
        return KeyType.X25519_MLKEM768 if self.hybrid else KeyType.MLKEM

    def _matches(self, key):
        expected = "X25519MLKEM768" if self.hybrid else self.parameter_set
        return (
            key.type == self._keytype()
            and (key.tags or {}).get("alg", expected) == expected
        )

    def _recipient(self, key, cek):
        if not self._matches(key) or KeyUse.ENCAPS not in key.uses:
            raise PermissionDenied("Encapsulation denied")
        pub, x = components(key.public, self.hybrid, False, self.parameter_set)
        secret, header = kem(
            kem_der(self.parameter_set, pub), alg=self.parameter_set
        )
        if self.hybrid:
            ephemeral, private = generate("X25519")
            secret += agree(private, XPUB + x)
            header += ephemeral[-32:]
        info = context(self.suite, key.kid, key.version, header)
        iv = secrets.token_bytes(12)
        wrapped, tag = aead(AES, derive(secret, info), iv, cek, info)
        return RecipientInfo(
            key.kid, key.version, self.suite, header + wrapped + tag, iv
        )

    def _recover(self, keys, env):
        size = KEM_SIZES[self.parameter_set][1]
        count = size + (32 if self.hybrid else 0)
        if (
            env.enc_alg != AES
            or not isinstance(env.tag, bytes)
            or len({r.kid for r in env.recipients}) != len(env.recipients)
        ):
            raise IntegrityError("Invalid envelope")
        for r in env.recipients:
            if r.wrap_alg != self.suite or len(r.wrapped_key) != count + 48:
                raise IntegrityError("Invalid recipient")
        for key in keys:
            if not self._matches(key) or KeyUse.DECAPS not in key.uses:
                continue
            for r in env.recipients:
                if (key.kid, key.version) != (r.kid, r.version):
                    continue
                try:
                    priv, x = components(
                        key.material, self.hybrid, True, self.parameter_set
                    )
                    header = r.wrapped_key[:count]
                    secret = kem(
                        kem_der(self.parameter_set, priv, private=True),
                        header[:size],
                        alg=self.parameter_set,
                    )
                    if self.hybrid:
                        secret += agree(XPRIV + x, XPUB + header[size:])
                    info = context(self.suite, r.kid, r.version, header)
                    return aead(
                        AES,
                        derive(secret, info),
                        r.nonce,
                        r.wrapped_key[count:-16],
                        info,
                        r.wrapped_key[-16:],
                    )
                except (KeyError, TypeError, ValueError):
                    continue
        raise IntegrityError("No authorized recipient")

    async def encrypt_for_many(
        self,
        recipients,
        pt,
        *,
        payload_alg=None,
        recipient_alg=None,
        mode=None,
        aad=None,
        shared=None,
        opts=None,
    ):
        if (
            payload_alg not in (None, AES)
            or recipient_alg not in (None, self.suite)
            or mode not in (None, MreMode.SEALED_CEK_AEAD)
            or shared
            or opts
        ):
            raise UnsupportedAlgorithm("Unsupported envelope profile")
        if not recipients or len({k.kid for k in recipients}) != len(
            recipients
        ):
            raise ValueError("Unique recipients required")
        cek = secrets.token_bytes(32)
        iv = secrets.token_bytes(12)
        ct, tag = aead(AES, cek, iv, pt, aad or b"")
        return MultiRecipientEnvelope(
            AES,
            iv,
            ct,
            tag,
            tuple(self._recipient(k, cek) for k in recipients),
            aad,
        )

    async def open_for_many(self, my_identities, env, *, aad=None, opts=None):
        if opts:
            raise ValueError("Unsupported options")
        cek = self._recover(my_identities, env)
        if aad is not None and aad != env.aad:
            raise IntegrityError("AAD mismatch")
        try:
            return aead(AES, cek, env.nonce, env.ct, env.aad or b"", env.tag)
        except ValueError as e:
            raise IntegrityError("Invalid payload") from e

    async def open_for(self, my_identity, env, *, aad=None, opts=None):
        return await self.open_for_many([my_identity], env, aad=aad, opts=opts)

    async def rewrap(
        self, env, *, add=None, remove=None, recipient_alg=None, opts=None
    ):
        opts = opts or {}
        if recipient_alg not in (None, self.suite) or set(opts) - {
            "identities",
            "survivors",
        }:
            raise ValueError("Unsupported rewrap options")
        cek = self._recover(opts.get("identities", ()), env)
        plain = aead(AES, cek, env.nonce, env.ct, env.aad or b"", env.tag)
        old = {r.kid for r in env.recipients}
        add = tuple(add or ())
        if remove:
            keep = tuple(opts.get("survivors", ()))
            if not set(remove) <= old or {
                (k.kid, k.version) for k in keep
            } != {
                (r.kid, r.version)
                for r in env.recipients
                if r.kid not in remove
            }:
                raise ValueError(
                    "Supply trusted public keys for every survivor"
                )
            return await self.encrypt_for_many(keep + add, plain, aad=env.aad)
        if len(old.union(k.kid for k in add)) != len(old) + len(add):
            raise ValueError("Duplicate recipient")
        return replace(
            env,
            recipients=env.recipients
            + tuple(self._recipient(k, cek) for k in add),
        )
