import asyncio
from swarmauri_crypto_openssl import OpenSslCrypto

from swarmauri_standard.records.crypto import CryptoKeyRef as KeyRef
from swarmauri_base.crypto.enums import KeyType, KeyUse, ExportPolicy
import secrets


async def main():
    provider = OpenSslCrypto()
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


asyncio.run(main())
