"""In-memory key provider for symmetric and asymmetric algorithms.

This module offers :class:`LocalKeyProvider` for quick development and testing
without external dependencies.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import secrets
from typing import Iterable, Mapping, Optional, Tuple, Dict, Literal

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.asymmetric import ed25519, rsa, ec, x25519

from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase
from swarmauri_crypto_mlkem.parameters import (
    KEY_ALGS,
    available,
    key_pair,
    key_type,
)
from swarmauri_core.key_providers import IKeySpec
from swarmauri_keyspec_default import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_base.crypto.enums import ExportPolicy
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_base.crypto.enums import KeyType


def _b64u(b: bytes) -> str:
    """URL-safe base64 encoding without padding.

    b (bytes): Data to encode.
    RETURNS (str): Encoded string.
    """

    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def _serialization_option(container, name: Optional[str], default):
    if not name:
        return default
    try:
        return getattr(container, name)
    except AttributeError as exc:
        raise ValueError(f"Unsupported serialization option: {name}") from exc


def _serialize_keypair(priv, spec: IKeySpec) -> tuple[bytes, Optional[bytes]]:
    """Serialize a private key and its public counterpart.

    priv: The private key to serialize.
    spec (KeySpec): Options controlling the encoding.
    RETURNS (Tuple[bytes, Optional[bytes]]): Private bytes and public bytes.
    """

    encoding = _serialization_option(
        serialization.Encoding,
        spec.encoding,
        serialization.Encoding.PEM,
    )
    public_format = _serialization_option(
        serialization.PublicFormat,
        spec.public_format,
        serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    public = priv.public_key().public_bytes(
        encoding=encoding, format=public_format
    )

    material: Optional[bytes] = None
    if spec.export_policy != ExportPolicy.PUBLIC_ONLY:
        private_format = _serialization_option(
            serialization.PrivateFormat,
            spec.private_format,
            serialization.PrivateFormat.PKCS8,
        )
        if spec.encryption and spec.encryption != "NoEncryption":
            raise ValueError(f"Unsupported encryption: {spec.encryption}")
        material = priv.private_bytes(
            encoding,
            private_format,
            serialization.NoEncryption(),
        )

    return material, public


class LocalKeyProvider(KeyProviderBase):
    """Store and manage keys entirely in memory.

    create_key(spec) -> CryptoKeyRef:
        Generate a key according to ``spec`` and store it.
    import_key(spec, material, public=None) -> CryptoKeyRef:
        Register an existing key pair or secret.
    rotate_key(kid, spec_overrides=None) -> CryptoKeyRef:
        Produce a new version for ``kid``.
    jwks(prefix_kids=None) -> dict:
        Export all public keys as a JWKS document.
    """

    type: Literal["LocalKeyProvider"] = "LocalKeyProvider"

    def __init__(self) -> None:
        super().__init__()
        self._store: Dict[str, Dict[int, ICryptoKeyRef]] = {}

    def supports(self) -> Mapping[str, Iterable[str]]:
        algs: tuple[str, ...] = (
            KeyAlg.AES256_GCM.value,
            KeyAlg.ED25519.value,
            KeyAlg.X25519.value,
            KeyAlg.X25519MLKEM768.value,
            *(a.value for a in available()),
            KeyAlg.RSA_OAEP_SHA256.value,
            KeyAlg.RSA_PSS_SHA256.value,
            KeyAlg.ECDSA_P256_SHA256.value,
        )
        return {
            "class": ("sym", "asym"),
            "algs": algs,
            "features": (
                "create",
                "rotate",
                "import",
                "jwks",
                "hkdf",
                "random",
            ),
        }

    async def create_key(self, spec: IKeySpec) -> ICryptoKeyRef:
        kid = hashlib.sha256(os.urandom(16)).hexdigest()[:16]
        version = 1

        if spec.alg in KEY_ALGS:
            if spec.klass != KeyClass.asymmetric:
                raise ValueError("KEM keys must be asymmetric")
            public, material = key_pair(spec.alg)
            if spec.export_policy != ExportPolicy.SECRET_WHEN_ALLOWED:
                material = None
        elif spec.klass == KeyClass.symmetric:
            if spec.alg != KeyAlg.AES256_GCM:
                raise ValueError(f"Unsupported symmetric alg: {spec.alg}")
            material = secrets.token_bytes(32)
            public = None
        else:
            if spec.alg == KeyAlg.ED25519:
                sk = ed25519.Ed25519PrivateKey.generate()
            elif spec.alg == KeyAlg.X25519:
                sk = x25519.X25519PrivateKey.generate()
            elif spec.alg in (KeyAlg.RSA_OAEP_SHA256, KeyAlg.RSA_PSS_SHA256):
                bits = spec.size_bits or 3072
                sk = rsa.generate_private_key(
                    public_exponent=65537, key_size=bits
                )
            elif spec.alg == KeyAlg.ECDSA_P256_SHA256:
                sk = ec.generate_private_key(ec.SECP256R1())
            else:
                raise ValueError(f"Unsupported asymmetric alg: {spec.alg}")
            material, public = _serialize_keypair(sk, spec)

        ref = CryptoKeyRef(
            kid=kid,
            version=version,
            type=key_type(spec.alg) if spec.alg in KEY_ALGS else "OPAQUE",
            uses=tuple(spec.uses),
            export_policy=spec.export_policy,
            public=public,
            material=(
                material if spec.export_policy != ExportPolicy.NONE else None
            ),
            tags={
                "label": spec.label,
                **(spec.tags or {}),
                "alg": spec.alg.value,
            },
            fingerprint=self._fingerprint(
                public=public, material=material, kid=kid
            ),
        )
        self._store.setdefault(kid, {})[version] = ref
        return ref

    async def import_key(
        self,
        spec: IKeySpec,
        material: bytes,
        *,
        public: Optional[bytes] = None,
    ) -> ICryptoKeyRef:
        if spec.alg in KEY_ALGS and not isinstance(material, bytes):
            raise ValueError("Private key material must be bytes")
        if spec.alg in KEY_ALGS:
            if spec.klass != KeyClass.asymmetric:
                raise ValueError("KEM keys must be asymmetric")
            public, material = key_pair(spec.alg, material, public)
        kid = hashlib.sha256(
            (spec.alg.value.encode() if spec.alg in KEY_ALGS else b"")
            + material
        ).hexdigest()[:16]
        if (
            spec.alg in KEY_ALGS
            and spec.export_policy != ExportPolicy.SECRET_WHEN_ALLOWED
        ):
            material = None
        ref = CryptoKeyRef(
            kid=kid,
            version=1,
            type=key_type(spec.alg) if spec.alg in KEY_ALGS else "OPAQUE",
            uses=tuple(spec.uses),
            export_policy=spec.export_policy,
            public=public,
            material=(
                material if spec.export_policy != ExportPolicy.NONE else None
            ),
            tags={
                "label": spec.label,
                **(spec.tags or {}),
                "alg": spec.alg.value,
                "imported": True,
            },
            fingerprint=self._fingerprint(
                public=public, material=material, kid=kid
            ),
        )
        self._store.setdefault(kid, {})[1] = ref
        return ref

    async def rotate_key(
        self, kid: str, *, spec_overrides: Optional[dict] = None
    ) -> ICryptoKeyRef:
        if kid not in self._store:
            raise KeyError(f"Unknown kid: {kid}")
        latest = max(self._store[kid])
        base = self._store[kid][latest]
        alg = KeyAlg(base.tags["alg"])
        spec = KeySpec(
            klass=(
                KeyClass.symmetric
                if alg == KeyAlg.AES256_GCM
                else KeyClass.asymmetric
            ),
            alg=alg,
            size_bits=(spec_overrides or {}).get("size_bits"),
            label=base.tags.get("label"),
            export_policy=base.export_policy,
            uses=tuple(base.uses),
            tags=base.tags,
        )
        new_ref = await self.create_key(spec)
        self._store.pop(new_ref.kid)
        rotated = new_ref.__class__(
            **{**new_ref.__dict__, "kid": kid, "version": latest + 1}
        )
        self._store[kid][latest + 1] = rotated
        return rotated

    async def destroy_key(
        self, kid: str, version: Optional[int] = None
    ) -> bool:
        bucket = self._store.get(kid)
        if not bucket:
            return False
        if version is None:
            del self._store[kid]
            return True
        bucket.pop(version, None)
        if not bucket:
            del self._store[kid]
        return True

    async def get_key(
        self,
        kid: str,
        version: Optional[int] = None,
        *,
        include_secret: bool = False,
    ) -> ICryptoKeyRef:
        bucket = self._store[kid]
        v = version or max(bucket)
        ref = bucket[v]
        if (
            ref.key_type in (KeyType.X25519_MLKEM768, KeyType.MLKEM)
            and not include_secret
        ):
            return ref.revised(material=None)
        if include_secret or ref.material is None:
            return ref
        return ref

    async def list_versions(self, kid: str) -> Tuple[int, ...]:
        return tuple(sorted(self._store[kid].keys()))

    async def get_public_jwk(
        self, kid: str, version: Optional[int] = None
    ) -> dict:
        ref = await self.get_key(kid, version)
        alg = KeyAlg(ref.tags["alg"])
        if alg == KeyAlg.X25519MLKEM768:
            return {**json.loads(ref.public), "kid": ref.kid}
        if alg == KeyAlg.ED25519:
            pk = serialization.load_pem_public_key(ref.public)
            raw = pk.public_bytes(
                serialization.Encoding.Raw, serialization.PublicFormat.Raw
            )
            return {
                "kty": "OKP",
                "crv": "Ed25519",
                "x": _b64u(raw),
                "kid": f"{ref.kid}.{ref.version}",
            }
        if alg in (KeyAlg.RSA_OAEP_SHA256, KeyAlg.RSA_PSS_SHA256):
            pk = serialization.load_pem_public_key(ref.public)
            pn = pk.public_numbers()
            n = pn.n.to_bytes((pn.n.bit_length() + 7) // 8, "big")
            e = pn.e.to_bytes((pn.e.bit_length() + 7) // 8, "big")
            return {
                "kty": "RSA",
                "n": _b64u(n),
                "e": _b64u(e),
                "kid": f"{ref.kid}.{ref.version}",
            }
        if alg == KeyAlg.ECDSA_P256_SHA256:
            pk = serialization.load_pem_public_key(ref.public)
            nums = pk.public_numbers()
            x = nums.x.to_bytes(32, "big")
            y = nums.y.to_bytes(32, "big")
            return {
                "kty": "EC",
                "crv": "P-256",
                "x": _b64u(x),
                "y": _b64u(y),
                "kid": f"{ref.kid}.{ref.version}",
            }
        if alg == KeyAlg.X25519:
            pk = serialization.load_pem_public_key(ref.public)
            raw = pk.public_bytes(
                serialization.Encoding.Raw, serialization.PublicFormat.Raw
            )
            return {
                "kty": "OKP",
                "crv": "X25519",
                "x": _b64u(raw),
                "kid": f"{ref.kid}.{ref.version}",
            }
        if alg == KeyAlg.AES256_GCM:
            return {
                "kty": "oct",
                "alg": "A256GCM",
                "kid": f"{ref.kid}.{ref.version}",
            }
        raise ValueError(f"Unsupported alg for JWK export: {alg}")

    async def jwks(self, *, prefix_kids: Optional[str] = None) -> dict:
        out = []
        for _kid, versions in self._store.items():
            if prefix_kids and not _kid.startswith(prefix_kids):
                continue
            v = max(versions)
            out.append(await self.get_public_jwk(_kid, v))
        return {"keys": out}

    async def random_bytes(self, n: int) -> bytes:
        return secrets.token_bytes(n)

    async def hkdf(
        self, ikm: bytes, *, salt: bytes, info: bytes, length: int
    ) -> bytes:
        return HKDF(
            algorithm=hashes.SHA256(), length=length, salt=salt, info=info
        ).derive(ikm)
