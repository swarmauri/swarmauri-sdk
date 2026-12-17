import asyncio
from swarmauri_signing_slhdsa import SlhDsaSigner


async def main():
    provider = SlhDsaSigner()
    key = provider.generate_key("local")
    signed = await provider.sign_bytes(key, b"example")
    assert await provider.verify_bytes(
        b"example", signed, opts={"pubkeys": [key.public]}
    )


asyncio.run(main())
