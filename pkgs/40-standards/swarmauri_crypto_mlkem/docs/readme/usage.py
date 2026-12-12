import asyncio

from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from swarmauri_core.crypto.types import ExportPolicy, KeyRef, KeyType, KeyUse
from swarmauri_crypto_mlkem import MlKemCrypto


async def main():
    kem = MLKEM768PrivateKey.generate()
    public = KeyRef(
        "demo",
        1,
        KeyType.MLKEM,
        (KeyUse.ENCAPS,),
        ExportPolicy.PUBLIC_ONLY,
        public=kem.public_key().public_bytes_raw(),
    )
    private = KeyRef(
        "demo",
        1,
        KeyType.MLKEM,
        (KeyUse.DECAPS,),
        ExportPolicy.SECRET_WHEN_ALLOWED,
        material=kem.private_bytes_raw(),
    )
    crypto = MlKemCrypto()
    secret, ciphertext = await crypto.encaps(public)
    assert await crypto.decaps(private, ciphertext) == secret


asyncio.run(main())
