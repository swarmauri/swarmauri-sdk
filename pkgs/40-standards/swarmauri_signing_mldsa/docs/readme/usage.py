import asyncio
from swarmauri_signing_mldsa import MlDsaSigner


async def main():
    provider = MlDsaSigner()
    key = provider.generate_key("local")
    signed = await provider.sign_bytes(key, b"example")
    assert await provider.verify_bytes(
        b"example", signed, opts={"pubkeys": [key.public]}
    )


asyncio.run(main())
