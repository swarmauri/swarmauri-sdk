import asyncio

from swarmauri_storedimage_default import StoredImage
from swarmauri_imagestore_memory import MemoryImageStore


def test_roundtrip():
    async def exercise():
        store = MemoryImageStore()
        image = StoredImage("photo", b"first", "image/png", 1, 2)
        await store.put(image)
        assert await store.get(image.id) == image
        assert await MemoryImageStore().get(image.id) is None
        await store.put(StoredImage("photo", b"next", "image/png"))
        assert (await store.get(image.id)).data == b"next"
        await store.delete(image.id)
        await store.delete(image.id)
        assert await store.get(image.id) is None

    asyncio.run(exercise())
