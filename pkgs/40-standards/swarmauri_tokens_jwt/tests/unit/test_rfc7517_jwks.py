import base64
import pytest
from swarmauri_tokens_jwt import JWTTokenService
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_core.key_providers import IKeyProvider


class DummyKeyProvider(IKeyProvider):
    def __init__(self) -> None:
        self.secret = b"secret"
        self.kid = "sym"
        self.version = 1

    def supports(self) -> dict[str, list[str]]:
        return {}

    async def create_key(self, spec):  # pragma: no cover - unused
        raise NotImplementedError

    async def import_key(
        self, spec, material, *, public=None
    ):  # pragma: no cover - unused
        raise NotImplementedError

    async def rotate_key(
        self, kid: str, *, spec_overrides: dict | None = None
    ):  # pragma: no cover - unused
        raise NotImplementedError

    async def destroy_key(
        self, kid: str, version: int | None = None
    ) -> bool:  # pragma: no cover - unused
        return False

    async def get_key(
        self,
        kid: str,
        version: int | None = None,
        *,
        include_secret: bool = False,
    ) -> ICryptoKeyRef:
        material = self.secret if include_secret else None
        return CryptoKeyRef(
            kid=self.kid,
            version=self.version,
            key_type=KeyType.OPAQUE,
            uses=(KeyUse.SIGN,),
            export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
            material=material,
        )

    async def jwks(self) -> dict:
        k = base64.urlsafe_b64encode(self.secret).rstrip(b"=").decode()
        return {
            "keys": [
                {
                    "kty": "oct",
                    "kid": f"{self.kid}.{self.version}",
                    "k": k,
                },
                {"kty": "OCT", "kid": "uppercase", "k": k},
                {"kty": "OKP", "kid": "private", "d": "private"},
                {"kty": "RSA", "kid": "prime", "p": "private"},
                {"kid": "missing-type"},
                None,
                {
                    "kty": "RSA",
                    "kid": "mislabelled",
                    "n": "public-modulus",
                    "e": "AQAB",
                    "k": k,
                },
                {
                    "kty": "RSA",
                    "kid": "asymmetric.1",
                    "n": "public-modulus",
                    "e": "AQAB",
                },
            ],
            "issuer": "https://issuer.example",
        }

    async def list_versions(self, kid: str):  # pragma: no cover - unused
        return (1,)

    async def get_public_jwk(
        self, kid: str, version: int | None = None
    ) -> dict:  # pragma: no cover - unused
        return {}

    async def random_bytes(self, n: int) -> bytes:  # pragma: no cover - unused
        raise NotImplementedError

    async def hkdf(
        self, ikm: bytes, *, salt: bytes, info: bytes, length: int
    ) -> bytes:  # pragma: no cover - unused
        raise NotImplementedError


@pytest.mark.unit
@pytest.mark.asyncio
async def test_rfc7517_jwks_excludes_symmetric_key_material() -> None:
    svc = JWTTokenService(DummyKeyProvider())
    jwks = await svc.jwks()
    assert jwks == {
        "keys": [
            {
                "kty": "RSA",
                "kid": "asymmetric.1",
                "n": "public-modulus",
                "e": "AQAB",
            }
        ],
        "issuer": "https://issuer.example",
    }
