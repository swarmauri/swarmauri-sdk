import asyncio

import pytest
from cryptwalk_crypto import LocalInventory
from swarmauri_core.crypto.types import ExportPolicy, KeyUse
from swarmauri_keyprovider_cryptwalk import CryptwalkKeyProvider


@pytest.mark.unit
def test_adapter():
    client = LocalInventory()
    x = CryptwalkKeyProvider(client=client)
    assert "LocalInventory" not in x.model_dump_json()

    async def check():
        from swarmauri_core.key_providers.types import (
            KeyAlg,
            KeyClass,
            KeySpec,
        )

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
