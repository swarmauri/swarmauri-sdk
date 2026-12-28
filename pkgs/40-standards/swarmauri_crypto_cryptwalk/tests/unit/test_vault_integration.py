import asyncio

import pytest
from swarmauri_base.crypto.enums import ExportPolicy, KeyType
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_crypto_cryptwalk import CryptwalkCrypto


@pytest.mark.unit
def test_injected_client():
    from types import SimpleNamespace
    from unittest.mock import Mock

    client = Mock()
    client.get.return_value = SimpleNamespace(algorithm="AES256_GCM")
    client.seal.return_value = (b"N" * 12, b"ciphertext" + b"T" * 16)
    client.open.return_value = b"message"
    adapter = CryptwalkCrypto(client=client)
    key = KeyRef("key", 1, KeyType.SYMMETRIC, (), ExportPolicy.NONE)
    packet = asyncio.run(adapter.encrypt(key, b"message", aad=b"context"))
    client.seal.assert_called_once_with("key", 1, b"message", b"context")
    assert packet.ct == b"ciphertext" and packet.tag == b"T" * 16
    assert asyncio.run(adapter.decrypt(key, packet)) == b"message"
    client.open.assert_called_once_with(
        "key", 1, b"N" * 12, b"ciphertext" + b"T" * 16, b"context"
    )
    with pytest.raises(ValueError):
        asyncio.run(adapter.encrypt(key, b"message", nonce=b"N" * 12))


@pytest.mark.integration
def test_local_inventory():
    from pytest import importorskip

    LocalInventory = importorskip(
        "cryptwalk_crypto",
        reason="Requires the host's Cryptwalk suite",
        exc_type=ModuleNotFoundError,
    ).LocalInventory
    client = LocalInventory()
    x = CryptwalkCrypto(client=client)
    assert "LocalInventory" not in x.model_dump_json()

    async def check():
        from cryptography.exceptions import InvalidTag

        for alg in x.supports()["encrypt"]:
            m = client.create(
                alg, ("encrypt", "decrypt", "wrap", "unwrap"), "none"
            )
            k = KeyRef(m.kid, 1, KeyType.SYMMETRIC, (), ExportPolicy.NONE)
            p = await x.encrypt(k, b"hello", aad=b"a")
            assert await x.decrypt(k, p, aad=b"a") == b"hello"
            with pytest.raises(InvalidTag):
                await x.decrypt(k, p, aad=b"b")
            assert await x.unwrap(k, await x.wrap(k, dek=b"test")) == b"test"

    asyncio.run(check())
