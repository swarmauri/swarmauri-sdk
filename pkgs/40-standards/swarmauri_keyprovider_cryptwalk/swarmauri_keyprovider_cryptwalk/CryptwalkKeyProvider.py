from typing import Literal

from pydantic import ConfigDict, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef


@ComponentBase.register_model()
class CryptwalkKeyProvider(KeyProviderBase):
    type: Literal["CryptwalkKeyProvider"] = "CryptwalkKeyProvider"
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
        return {"algorithms": ("AES256_GCM", "CHACHA20_POLY1305", "ED25519")}

    def _ref(self, m):
        return KeyRef(
            m.kid,
            m.version,
            KeyType.ED25519 if m.algorithm == "ED25519" else KeyType.SYMMETRIC,
            tuple(KeyUse(x) for x in m.uses),
            ExportPolicy(m.policy),
            uri=f"cryptwalk:{m.kid}:{m.version}",
            public=m.public,
            tags={"alg": m.algorithm},
        )

    def _create(self, spec, **kwargs):
        if spec.klass.value != (
            "asym" if spec.alg.value == "ED25519" else "sym"
        ) or spec.size_bits not in (None, 256):
            raise ValueError("incompatible specification")
        return self._ref(
            self.client.create(
                spec.alg.value,
                [u.value for u in spec.uses],
                spec.export_policy.value,
                **kwargs,
            )
        )

    async def create_key(self, spec):
        return self._create(spec)

    async def import_key(self, spec, material, *, public=None):
        if not isinstance(material, bytes):
            raise TypeError("expected raw key")
        return self._create(spec, material=material, public=public)

    async def rotate_key(self, kid, *, spec_overrides=None):
        if spec_overrides:
            raise ValueError("rotation preserves policy")
        return self._ref(self.client.rotate(kid))

    async def destroy_key(self, kid, version=None):
        return self.client.destroy(kid, version)

    async def get_key(self, kid, version=None, *, include_secret=False):
        if include_secret:
            raise PermissionError()
        return self._ref(self.client.get(kid, version))

    async def get_key_by_ref(self, key_ref, *, include_secret=False):
        scheme, kid, version = key_ref.split(":")
        if scheme != "cryptwalk":
            raise ValueError("unknown scheme")
        return await self.get_key(
            kid, int(version), include_secret=include_secret
        )

    async def list_versions(self, kid):
        return self.client.versions(kid)

    async def get_public_jwk(self, kid, version=None):
        return self.client.jwk(kid, version)

    async def jwks(self, *, prefix_kids=None):
        return self.client.jwks(prefix_kids or "")

    async def random_bytes(self, n):
        return self.client.random_bytes(n)

    async def hkdf(self, ikm, *, salt, info, length):
        return self.client.hkdf(ikm, salt=salt, info=info, length=length)
