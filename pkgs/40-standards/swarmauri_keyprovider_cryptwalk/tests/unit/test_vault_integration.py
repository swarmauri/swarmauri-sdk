import asyncio

import pytest
from swarmauri_base.crypto.enums import ExportPolicy, KeyUse
from swarmauri_keyprovider_cryptwalk import CryptwalkKeyProvider


@pytest.mark.unit
def test_injected_client():
    from types import SimpleNamespace
    from unittest.mock import Mock

    from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
    from swarmauri_base.key_providers import KeySpec

    client = Mock()
    client.create.return_value = SimpleNamespace(
        kid="key",
        version=1,
        algorithm="ED25519",
        uses=("sign",),
        policy="public_only",
        public=b"pub",
    )
    adapter = CryptwalkKeyProvider(client=client)
    spec = KeySpec(
        KeyClass.asymmetric,
        KeyAlg.ED25519,
        (KeyUse.SIGN,),
        ExportPolicy.PUBLIC_ONLY,
    )
    key = asyncio.run(adapter.create_key(spec))
    client.create.assert_called_once_with("ED25519", ["sign"], "public_only")
    assert key.uri == "cryptwalk:key:1" and key.material is None
    with pytest.raises(PermissionError):
        asyncio.run(adapter.get_key("key", include_secret=True))
    client.get.assert_not_called()


@pytest.mark.integration
def test_local_inventory():
    from pytest import importorskip

    LocalInventory = importorskip(
        "cryptwalk_crypto",
        reason="Requires the host's Cryptwalk suite",
        exc_type=ModuleNotFoundError,
    ).LocalInventory
    client = LocalInventory()
    x = CryptwalkKeyProvider(client=client)
    assert "LocalInventory" not in x.model_dump_json()

    async def check():
        from swarmauri_base.key_providers.enums import KeyAlg, KeyClass
        from swarmauri_base.key_providers import KeySpec

        spec = KeySpec(
            KeyClass.asymmetric,
            KeyAlg.ED25519,
            (KeyUse.SIGN, KeyUse.VERIFY),
            ExportPolicy.PUBLIC_ONLY,
        )
        ref = await x.create_key(spec)
        assert ref.material is None and await x.get_key_by_ref(ref.uri) == ref
        with pytest.raises(PermissionError):
            await x.get_key(ref.kid, include_secret=True)
        assert (await x.rotate_key(ref.kid)).version == 2
        assert await x.list_versions(ref.kid) == (1, 2)
        assert len((await x.jwks())["keys"]) == 2
        assert await x.destroy_key(ref.kid)
        assert (
            len(await x.hkdf(b"ikm", salt=b"salt", info=b"info", length=32))
            == 32
        )

    asyncio.run(check())
