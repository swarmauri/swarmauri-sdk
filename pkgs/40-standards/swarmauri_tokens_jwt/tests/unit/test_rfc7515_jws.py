import base64
import json
import pytest
from swarmauri_tokens_jwt import JWTTokenService
from swarmauri_base.crypto.enums import ExportPolicy, JWAAlg, KeyType, KeyUse
from swarmauri_core.crypto import ICryptoKeyRef
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_core.key_providers import IKeyProvider


class DummyKeyProvider(IKeyProvider):
    def __init__(self) -> None:
        self.secret = b"0123456789abcdef" * 2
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
                {"kty": "oct", "kid": f"{self.kid}.{self.version}", "k": k}
            ]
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
async def test_rfc7515_header_alg() -> None:
    svc = JWTTokenService(DummyKeyProvider())
    token = await svc.mint({}, alg=JWAAlg.HS256, kid="sym")
    b64_hdr = token.split(".")[0]
    pad = "=" * ((4 - len(b64_hdr) % 4) % 4)
    header = json.loads(base64.urlsafe_b64decode(b64_hdr + pad))
    assert header["alg"] == JWAAlg.HS256.value
