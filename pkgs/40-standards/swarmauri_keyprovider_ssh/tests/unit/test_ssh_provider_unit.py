import pytest

from swarmauri_keyprovider_ssh import SshKeyProvider
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
from swarmauri_base.crypto.enums import ExportPolicy, KeyUse


@pytest.mark.unit
@pytest.mark.asyncio
async def test_create_rsa_jwk() -> None:
    kp = SshKeyProvider()
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.RSA_PSS_SHA256,
        uses=(KeyUse.SIGN, KeyUse.VERIFY),
        export_policy=ExportPolicy.PUBLIC_ONLY,
        size_bits=3072,
    )
    ref = await kp.create_key(spec)
    jwk = await kp.get_public_jwk(ref.kid)
    assert jwk["kty"] == "RSA"
