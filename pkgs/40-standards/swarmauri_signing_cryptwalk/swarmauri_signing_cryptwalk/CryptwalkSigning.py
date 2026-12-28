from typing import Literal

from pydantic import ConfigDict, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.signing.SigningBase import SigningBase


@ComponentBase.register_model()
class CryptwalkSigning(SigningBase):
    type: Literal["CryptwalkSigning"] = "CryptwalkSigning"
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
        return {"sign_bytes": ("ED25519",), "verify_bytes": ("ED25519",)}

    async def sign_bytes(self, key, payload, *, alg=None, opts=None):
        from swarmauri_standard.records.signing import Signature

        if alg not in (None, "ED25519") or opts:
            raise ValueError("unsupported signing options")
        return [
            Signature(
                key.kid,
                key.version,
                "raw",
                "detached",
                "ED25519",
                self.client.sign(key.kid, key.version, payload),
            )
        ]

    async def verify_bytes(
        self, payload, signatures, *, require=None, opts=None
    ):
        if require or opts or not signatures:
            return False
        try:
            return all(
                (s.alg, s.mode, s.format) == ("ED25519", "detached", "raw")
                and self.client.verify(s.kid, s.version, payload, s.artifact)
                for s in signatures
            )
        except (KeyError, PermissionError, ValueError):
            return False
