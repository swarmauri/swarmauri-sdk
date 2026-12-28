import asyncio

import pytest
from swarmauri_base.crypto.enums import ExportPolicy, KeyType
from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_signing_cryptwalk import CryptwalkSigning


@pytest.mark.unit
def test_injected_client():
    from unittest.mock import Mock

    client = Mock()
    client.sign.return_value = b"signature"
    client.verify.return_value = True
    adapter = CryptwalkSigning(client=client)
    key = KeyRef("key", 1, KeyType.ED25519, (), ExportPolicy.PUBLIC_ONLY)
    sig = asyncio.run(adapter.sign_bytes(key, b"message"))
    client.sign.assert_called_once_with("key", 1, b"message")
    assert asyncio.run(adapter.verify_bytes(b"message", sig))
    client.verify.assert_called_once_with("key", 1, b"message", b"signature")
    with pytest.raises(ValueError):
        asyncio.run(adapter.sign_bytes(key, b"message", alg="unsupported"))


@pytest.mark.integration
def test_local_inventory():
    from pytest import importorskip

    LocalInventory = importorskip(
        "cryptwalk_crypto",
        reason="Requires the host's Cryptwalk suite",
        exc_type=ModuleNotFoundError,
    ).LocalInventory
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
