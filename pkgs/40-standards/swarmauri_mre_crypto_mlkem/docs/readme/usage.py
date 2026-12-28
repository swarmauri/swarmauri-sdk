import asyncio
from swarmauri_mre_crypto_mlkem import MlKemMreCrypto


async def main():
    provider = MlKemMreCrypto()
    key = provider.generate_key("desktop")
    other = provider.generate_key("phone")
    env = await provider.encrypt_for_many(
        [key, other], b"example", aad=b"record-1"
    )
    assert await provider.open_for(key, env, aad=b"record-1") == b"example"
    assert await provider.open_for(other, env) == b"example"


asyncio.run(main())
