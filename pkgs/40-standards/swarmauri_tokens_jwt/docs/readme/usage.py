import asyncio
import base64
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from swarmauri_tokens_jwt import JWTTokenService
from swarmauri_base.crypto.enums import ExportPolicy, KeyUse
from swarmauri_core.key_providers import IKeyProvider
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_base.crypto.enums import JWAAlg, KeyType


def _b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


class InMemoryKeyProvider(IKeyProvider):
    def __init__(self) -> None:
        private_key = Ed25519PrivateKey.generate()
        self.private_material = private_key.private_bytes(
            serialization.Encoding.Raw,
            serialization.PrivateFormat.Raw,
            serialization.NoEncryption(),
        )
        self.public_material = private_key.public_key().public_bytes(
            serialization.Encoding.Raw,
            serialization.PublicFormat.Raw,
        )
        self.kid = "signing"
        self.version = 1

    def supports(self) -> dict[str, list[str]]:
        return {}

    async def create_key(self, spec):
        raise NotImplementedError

    async def import_key(self, spec, material, *, public=None):
        raise NotImplementedError

    async def rotate_key(self, kid, *, spec_overrides=None):
        raise NotImplementedError

    async def destroy_key(self, kid, version=None) -> bool:
        return False

    async def get_key(
        self, kid, version=None, *, include_secret=False
    ) -> ICryptoKeyRef:
        material = self.secret if include_secret else None
        return CryptoKeyRef(
            kid=self.kid,
            version=self.version,
            key_type=KeyType.OPAQUE,
            uses=(KeyUse.SIGN,),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            material=material,
            public=self.public_material,
        )

    async def list_versions(self, kid):
        return (self.version,)

    async def get_public_jwk(self, kid, version=None):
        return {
            "kty": "OKP",
            "crv": "Ed25519",
            "kid": f"{self.kid}.{self.version}",
            "x": _b64url(self.public_material),
        }

    async def jwks(self) -> dict:
        return {"keys": [await self.get_public_jwk(self.kid, self.version)]}

    async def random_bytes(self, n: int) -> bytes:
        return b"\x00" * n

    async def hkdf(
        self, ikm: bytes, *, salt: bytes, info: bytes, length: int
    ) -> bytes:
        return b"\x00" * length


async def main() -> None:
    svc = JWTTokenService(InMemoryKeyProvider(), default_issuer="issuer")
    token = await svc.mint(
        {"sub": "alice"},
        alg=JWAAlg.EDDSA,
        kid="signing",
        lifetime_s=600,  # override the default one-hour lifetime if needed
    )
    claims = await svc.verify(token, issuer="issuer")
    assert claims["sub"] == "alice"


asyncio.run(main())
