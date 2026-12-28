import pytest
from swarmauri_crypto_chacha import ChaChaCrypto

from swarmauri_cryptorecords_default import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
import secrets


@pytest.mark.unit
@pytest.mark.asyncio
async def test_provider():
    provider = ChaChaCrypto()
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


@pytest.mark.unit
@pytest.mark.asyncio
async def test_xchacha_capability():
    provider = ChaChaCrypto()
    profile = "XChaCha20-Poly1305"
    key = KeyRef(
        "test",
        1,
        KeyType.SYMMETRIC,
        (KeyUse.ENCRYPT, KeyUse.DECRYPT),
        ExportPolicy.NONE,
        material=secrets.token_bytes(32),
    )
    if profile not in provider.supports()["encrypt"]:
        with pytest.raises(RuntimeError):
            await provider.encrypt(key, b"message", alg=profile)
        return
    result = await provider.encrypt(key, b"message", alg=profile)
    assert len(result.nonce) == 24
    assert await provider.decrypt(key, result) == b"message"


@pytest.mark.unit
@pytest.mark.asyncio
async def test_symmetric_operations_only():
    from swarmauri_base.crypto.errors import UnsupportedAlgorithm

    provider = ChaChaCrypto()
    assert set(provider.supports()) == {"encrypt", "decrypt", "wrap", "unwrap"}
    with pytest.raises(UnsupportedAlgorithm):
        await provider.encaps(None)
    with pytest.raises(UnsupportedAlgorithm):
        await provider.decaps(None, b"")
