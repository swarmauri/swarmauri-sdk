import asyncio

import pytest
from cryptwalk_crypto import LocalInventory
from swarmauri_core.crypto.types import ExportPolicy, KeyRef, KeyType
from swarmauri_crypto_cryptwalk import CryptwalkCrypto


@pytest.mark.unit
def test_adapter():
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
