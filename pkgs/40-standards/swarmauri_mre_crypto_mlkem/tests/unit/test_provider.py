import pytest
from swarmauri_mre_crypto_mlkem import MlKemMreCrypto


@pytest.mark.unit
@pytest.mark.asyncio
@pytest.mark.parametrize("name", ["ML-KEM-512", "ML-KEM-768", "ML-KEM-1024"])
async def test_provider(name):
    from swarmauri_crypto_openssl.native import library

    if library().OpenSSL_version_num() < 0x30500000:
        pytest.skip("OpenSSL 3.5 required for PQ algorithms")
    provider = MlKemMreCrypto(parameter_set=name)
    key = provider.generate_key("desktop")
    other = provider.generate_key("phone")
    env = await provider.encrypt_for_many(
        [key, other], b"example", aad=b"record-1"
    )
    assert await provider.open_for(key, env, aad=b"record-1") == b"example"
    assert await provider.open_for(other, env) == b"example"
    from swarmauri_base.crypto.errors import IntegrityError
    from dataclasses import replace

    with pytest.raises(IntegrityError):
        await provider.open_for(key, env, aad=b"wrong")
    with pytest.raises(IntegrityError):
        await provider.open_for(other, replace(env, tag=bytes(16)))
    new = provider.generate_key("new")
    added = await provider.rewrap(env, add=[new], opts={"identities": [key]})
    assert (
        added.ct == env.ct
        and await provider.open_for(new, added) == b"example"
    )
    rotated = await provider.rewrap(
        env, remove=["phone"], opts={"identities": [key], "survivors": [key]}
    )
    assert (
        rotated.ct != env.ct
        and await provider.open_for(key, rotated) == b"example"
    )
    with pytest.raises(IntegrityError):
        await provider.open_for(other, rotated)
