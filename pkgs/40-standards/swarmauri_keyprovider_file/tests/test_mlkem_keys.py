import pytest
from swarmauri_base.key_providers import KeySpec
from swarmauri_base.key_providers.enums import KeyClass, KeyAlg
from swarmauri_base.crypto.enums import ExportPolicy, KeyUse
from swarmauri_keyprovider_file import FileKeyProvider


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize(
    "alg", [KeyAlg.MLKEM512, KeyAlg.MLKEM768, KeyAlg.MLKEM1024]
)
async def test_key_lifecycle(alg, tmp_path):
    storage = bytes(32)
    provider = FileKeyProvider(tmp_path, hybrid_storage_key=storage)
    if alg not in provider.supports()["algs"]:
        pytest.skip("Backend unavailable")
    spec = KeySpec(
        KeyClass.asymmetric,
        alg,
        (KeyUse.ENCAPS, KeyUse.DECAPS),
        ExportPolicy.SECRET_WHEN_ALLOWED,
    )
    ref = await provider.create_key(spec)
    provider = FileKeyProvider(tmp_path, hybrid_storage_key=storage)
    assert (await provider.get_key(ref.kid)).material is None
    assert (
        await provider.get_key(ref.kid, include_secret=True)
    ).material == ref.material
    rotated = await provider.rotate_key(ref.kid)
    assert rotated.version == 2 and rotated.public != ref.public
    copy = await provider.import_key(spec, ref.material, public=ref.public)
    assert copy.public == ref.public
    with pytest.raises(ValueError):
        await provider.import_key(spec, ref.material, public=rotated.public)
