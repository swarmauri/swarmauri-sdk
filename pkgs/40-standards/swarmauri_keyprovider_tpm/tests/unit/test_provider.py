import pytest
from swarmauri_keyprovider_tpm import TpmKeyProvider


@pytest.mark.unit
@pytest.mark.asyncio
async def test_provider():
    configured = TpmKeyProvider(keys={"app": {1: "existing-windows-key"}})
    assert await configured.list_versions("app") == (1,)
    # With Windows TPM use await configured.sign_bytes("app", b"example").
    from swarmauri_base.crypto.errors import PermissionDenied
    from unittest.mock import patch

    with pytest.raises(PermissionDenied):
        await configured.get_key("app", include_secret=True)
    with pytest.raises(NotImplementedError):
        await configured.destroy_key("app")
    with patch(
        "swarmauri_keyprovider_tpm.provider.operate", return_value=b"mock"
    ) as mock:
        assert (await configured.get_key("app")).material is None
        assert await configured.sign_bytes("app", b"message") == b"mock"
        mock.assert_called_with("existing-windows-key", b"message")


@pytest.mark.unit
@pytest.mark.asyncio
async def test_public_jwk():
    import struct
    from unittest.mock import patch

    blob = (
        struct.pack("<4s5I", b"RSA1", 2048, 3, 256, 0, 0)
        + bytes.fromhex("010001")
        + bytes([255]) * 256
    )
    provider = TpmKeyProvider(keys={"app": {1: "old", 2: "current"}})
    with patch(
        "swarmauri_keyprovider_tpm.provider.operate", return_value=blob
    ) as mock:
        key = await provider.get_public_jwk("app")
        mock.assert_called_once_with("current")
        assert key["e"] == "AQAB" and key["alg"] == "PS256"
        assert "d" not in key
