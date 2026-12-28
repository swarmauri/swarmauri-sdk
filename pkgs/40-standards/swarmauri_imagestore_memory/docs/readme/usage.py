import asyncio

from swarmauri_storedimage_default import StoredImage
from swarmauri_imagestore_memory import MemoryImageStore


async def main():
    store = MemoryImageStore()
    await store.put(StoredImage("sample", b"image payload", "image/png"))
    print((await store.get("sample")).media_type)


if __name__ == "__main__":
    asyncio.run(main())
