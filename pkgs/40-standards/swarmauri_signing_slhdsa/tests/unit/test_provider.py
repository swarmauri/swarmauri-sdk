import pytest
from swarmauri_signing_slhdsa import SlhDsaSigner


@pytest.mark.unit
@pytest.mark.asyncio
async def test_provider():
    from swarmauri_crypto_openssl.native import library

    if library().OpenSSL_version_num() < 0x30500000:
        pytest.skip("OpenSSL 3.5 required for PQ algorithms")
    provider = SlhDsaSigner()
    key = provider.generate_key("local")
    signed = await provider.sign_bytes(key, b"example")
    assert await provider.verify_bytes(
        b"example", signed, opts={"pubkeys": [key.public]}
    )
    assert not await provider.verify_bytes(
        b"altered", signed, opts={"pubkeys": [key.public]}
    )
    assert not await provider.verify_bytes(
        b"example",
        signed * 2,
        require={"min_signers": 2},
        opts={"pubkeys": [key, key]},
    )
    assert not await provider.verify_bytes(
        b"example",
        signed,
        opts={"pubkeys": [provider.generate_key("other").public]},
    )
