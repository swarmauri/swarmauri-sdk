import asyncio

from cryptography.hazmat.primitives.asymmetric.mlkem import MLKEM768PrivateKey
from swarmauri_base.crypto.enums import ExportPolicy, KeyType, KeyUse
from swarmauri_standard.records.crypto import CryptoKeyRef
from swarmauri_crypto_mlkem import MlKemCrypto


async def main():
    kem = MLKEM768PrivateKey.generate()
    public = CryptoKeyRef(
        "demo",
        1,
        KeyType.MLKEM,
        (KeyUse.ENCAPS,),
        ExportPolicy.PUBLIC_ONLY,
        public=kem.public_key().public_bytes_raw(),
    )
    private = CryptoKeyRef(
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
