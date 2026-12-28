"""Detached ML-DSA signatures with DER keys or raw SSH composite keys."""

from typing import Literal
from . import composite
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.signing.SigningBase import SigningBase
from swarmauri_standard.records.signing import Signature
from swarmauri_base.crypto.enums import KeyUse, KeyType, ExportPolicy
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.errors import PermissionDenied, UnsupportedAlgorithm
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import mldsa
from swarmauri_crypto_openssl import native


_KEY_TYPES = {
    "ML-DSA-44": (mldsa.MLDSA44PrivateKey, mldsa.MLDSA44PublicKey),
    "ML-DSA-65": (mldsa.MLDSA65PrivateKey, mldsa.MLDSA65PublicKey),
    "ML-DSA-87": (mldsa.MLDSA87PrivateKey, mldsa.MLDSA87PublicKey),
}


def _generate(algorithm):
    if native.library().OpenSSL_version_num() >= 0x30500000:
        return native.generate(algorithm)
    # Older system libcrypto lacks ML-DSA. Use cryptography's ML-DSA
    # implementation, as for composite signatures, without changing algorithms.
    key = _KEY_TYPES[algorithm][0].generate()
    return (
        key.public_key().public_bytes(
            serialization.Encoding.DER,
            serialization.PublicFormat.SubjectPublicKeyInfo,
        ),
        key.private_bytes(
            serialization.Encoding.DER,
            serialization.PrivateFormat.PKCS8,
            serialization.NoEncryption(),
        ),
    )


def _signature(algorithm, der, payload, sig=None):
    if native.library().OpenSSL_version_num() >= 0x30500000:
        return native.signature(algorithm, der, payload, sig)
    if not isinstance(der, bytes) or not 0 < len(der) <= 65536:
        raise ValueError("invalid DER")
    if not isinstance(payload, bytes) or (
        sig is not None and not isinstance(sig, bytes)
    ):
        raise ValueError("bytes required")
    private, public = _KEY_TYPES[algorithm]
    if sig is None:
        key = serialization.load_der_private_key(der, password=None)
        if not isinstance(key, private):
            raise ValueError("wrong ML-DSA private key type")
        return key.sign(payload)
    try:
        key = serialization.load_der_public_key(der)
        if not isinstance(key, public):
            return False
        key.verify(sig, payload)
    except InvalidSignature:
        return False
    return True


@ComponentBase.register_type(SigningBase, "MlDsaSigner")
class MlDsaSigner(SigningBase):
    type: Literal["MlDsaSigner"] = "MlDsaSigner"
    algorithm: Literal[
        "ML-DSA-44",
        "ML-DSA-65",
        "ML-DSA-87",
        "ssh-mldsa44-ed25519",
        "mldsa44-ed25519",
    ] = "ML-DSA-65"

    def supports(self):
        return {
            "algs": (self.algorithm,),
            "formats": ("raw",),
            "modes": ("detached",),
        }

    def generate_key(self, kid, version=1):
        public, private = (
            composite.generate()
            if self.algorithm in composite.ALIASES
            else _generate(self.algorithm)
        )
        return KeyRef(
            kid,
            version,
            KeyType.OPAQUE,
            (KeyUse.SIGN, KeyUse.VERIFY),
            ExportPolicy.SECRET_WHEN_ALLOWED,
            public=public,
            material=private,
        )

    async def sign_bytes(self, key, payload, *, alg=None, opts=None):
        if alg not in (None, self.algorithm) or opts:
            raise UnsupportedAlgorithm("Unsupported signing profile")
        if KeyUse.SIGN not in key.uses:
            raise PermissionDenied("Signing not allowed")
        result = (
            composite.sign(key.material, payload)
            if self.algorithm in composite.ALIASES
            else _signature(self.algorithm, key.material, payload)
        )
        return (
            Signature(
                key.kid, key.version, "raw", "detached", self.algorithm, result
            ),
        )

    async def verify_bytes(
        self, payload, signatures, *, require=None, opts=None
    ):
        options = opts or {}
        if set(options) - {"pubkeys"} or set(require or {}) - {"min_signers"}:
            raise ValueError("Unsupported verification policy")
        needed = (require or {}).get("min_signers", 1)
        if type(needed) is not int or needed < 1:
            raise ValueError("Invalid threshold")
        trusted = set()
        for key in options.get("pubkeys", ()):
            if isinstance(key, KeyRef) and KeyUse.VERIFY not in key.uses:
                continue
            der = key.public if isinstance(key, KeyRef) else key
            for record in signatures:
                if isinstance(key, KeyRef) and (
                    record.kid,
                    record.version,
                ) != (
                    key.kid,
                    key.version,
                ):
                    continue
                if (record.alg, record.mode, record.format) != (
                    self.algorithm,
                    "detached",
                    "raw",
                ) or record.sig != record.artifact:
                    continue
                try:
                    if isinstance(record.artifact, bytes) and (
                        composite.verify(der, payload, record.artifact)
                        if self.algorithm in composite.ALIASES
                        else _signature(
                            self.algorithm, der, payload, record.artifact
                        )
                    ):
                        trusted.add(der)
                except ValueError:
                    continue
        return len(trusted) >= needed
