"""Detached ML-DSA signatures with DER keys or raw SSH composite keys."""

from typing import Literal
from . import composite
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.signing.SigningBase import SigningBase
from swarmauri_core.signing.types import Signature
from swarmauri_core.crypto.types import (
    KeyUse,
    KeyRef,
    KeyType,
    ExportPolicy,
    PermissionDenied,
    UnsupportedAlgorithm,
)
from swarmauri_crypto_openssl.native import generate, signature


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
            else generate(self.algorithm)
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
            else signature(self.algorithm, key.material, payload)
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
                        else signature(
                            self.algorithm, der, payload, record.artifact
                        )
                    ):
                        trusted.add(der)
                except ValueError:
                    continue
        return len(trusted) >= needed
