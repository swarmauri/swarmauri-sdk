import asyncio

import pytest
from cryptwalk_crypto import LocalInventory
from swarmauri_core.crypto.types import ExportPolicy, KeyRef, KeyType
from swarmauri_signing_cryptwalk import CryptwalkSigning


@pytest.mark.unit
def test_adapter():
    client = LocalInventory()
    x = CryptwalkSigning(client=client)
    assert "LocalInventory" not in x.model_dump_json()

    async def check():
        from cryptography.hazmat.primitives.asymmetric.ed25519 import (
            Ed25519PublicKey,
        )

        m = client.create("ED25519", ("sign", "verify"), "public_only")
        k = KeyRef(m.kid, 1, KeyType.ED25519, (), ExportPolicy.PUBLIC_ONLY)
        sig = await x.sign_bytes(k, b"msg")
        Ed25519PublicKey.from_public_bytes(m.public).verify(
            sig[0].artifact, b"msg"
        )
        assert await x.verify_bytes(b"msg", sig)
        assert not await x.verify_bytes(b"other", sig)

    asyncio.run(check())
