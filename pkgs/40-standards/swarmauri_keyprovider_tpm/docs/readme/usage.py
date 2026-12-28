import asyncio
from swarmauri_keyprovider_tpm import TpmKeyProvider


async def main():
    configured = TpmKeyProvider(keys={"app": {1: "existing-windows-key"}})
    assert await configured.list_versions("app") == (1,)
    # With Windows TPM use await configured.sign_bytes("app", b"example").


asyncio.run(main())
