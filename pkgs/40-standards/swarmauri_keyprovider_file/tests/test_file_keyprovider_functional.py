import pytest

from swarmauri_keyprovider_file import FileKeyProvider
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyClass, KeyAlg
from swarmauri_base.crypto.enums import ExportPolicy
from swarmauri_base.crypto.enums import KeyUse


@pytest.mark.asyncio
@pytest.mark.test
@pytest.mark.i9n
async def test_rotate_and_jwks(tmp_path):
    provider = FileKeyProvider(tmp_path)
    spec = KeySpec(
        klass=KeyClass.asymmetric,
        alg=KeyAlg.ED25519,
        uses=(KeyUse.SIGN,),
        export_policy=ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    ref = await provider.create_key(spec)
    await provider.rotate_key(ref.kid)
    jwks = await provider.jwks()
    assert any(k["kid"].startswith(ref.kid) for k in jwks["keys"])
