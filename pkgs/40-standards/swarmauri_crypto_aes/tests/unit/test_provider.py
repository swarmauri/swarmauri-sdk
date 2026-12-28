import pytest
from swarmauri_crypto_aes import AesCrypto

from swarmauri_cryptorecords_default import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
import secrets


@pytest.mark.unit
@pytest.mark.asyncio
async def test_provider():
    provider = AesCrypto()
    key = KeyRef(
        "local",
        1,
        KeyType.SYMMETRIC,
        (KeyUse.ENCRYPT, KeyUse.DECRYPT, KeyUse.WRAP, KeyUse.UNWRAP),
        ExportPolicy.NONE,
        material=secrets.token_bytes(32),
    )
    envelope = await provider.encrypt(key, b"example", aad=b"record-1")
    assert await provider.decrypt(key, envelope, aad=b"record-1") == b"example"
    from swarmauri_base.crypto.errors import IntegrityError, PermissionDenied
    from dataclasses import replace

    with pytest.raises(IntegrityError):
        await provider.decrypt(key, envelope, aad=b"wrong")
    with pytest.raises(IntegrityError):
        await provider.decrypt(key, replace(envelope, tag=b""))
    with pytest.raises(PermissionDenied):
        await provider.encrypt(replace(key, uses=()), b"")
    for alg in provider.supports()["encrypt"]:
        wrapped = await provider.wrap(key, dek=b"data key", wrap_alg=alg)
        assert await provider.unwrap(key, wrapped) == b"data key"
        with pytest.raises(IntegrityError):
            await provider.unwrap(key, replace(wrapped, tag=bytes(16)))
    if "AES-256-GCM" in provider.supports()["encrypt"]:
        result = await provider.encrypt(
            replace(key, material=bytes(32)), bytes(16), nonce=bytes(12)
        )
        assert result.ct.hex() == "cea7403d4d606b6e074ec5d3baf39d18"
        assert result.tag.hex() == "d0d1c8a799996bf0265b98b5d48ab919"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_symmetric_operations_only():
    from swarmauri_base.crypto.errors import UnsupportedAlgorithm

    provider = AesCrypto()
    assert set(provider.supports()) == {"encrypt", "decrypt", "wrap", "unwrap"}
    with pytest.raises(UnsupportedAlgorithm):
        await provider.encaps(None)
    with pytest.raises(UnsupportedAlgorithm):
        await provider.decaps(None, b"")
