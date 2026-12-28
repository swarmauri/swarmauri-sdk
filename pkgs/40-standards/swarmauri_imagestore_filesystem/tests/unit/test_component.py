import asyncio

from swarmauri_storedimage_default import StoredImage
from swarmauri_imagestore_filesystem import FilesystemImageStore


def test_reopen_replace_and_delete(tmp_path):
    async def exercise():
        original = FilesystemImageStore(root=tmp_path)
        image = StoredImage(
            "../photo", b"name\nimage", "image/png", 1, 2, "fixture"
        )
        await original.put(image)
        reopened = FilesystemImageStore(root=tmp_path)
        assert await reopened.get(image.id) == image
        await reopened.put(StoredImage(image.id, b"second", "image/png"))
        assert (await original.get(image.id)).data == b"second"
        await original.delete(image.id)
        await original.delete(image.id)
        assert await reopened.get(image.id) is None

    asyncio.run(exercise())
