import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_storedimage_default import StoredImage
from swarmauri_imagestore_filesystem import FilesystemImageStore


async def main():
    with TemporaryDirectory() as root:
        store = FilesystemImageStore(root=Path(root))
        await store.put(StoredImage("sample", b"image payload", "image/png"))
        reopened = FilesystemImageStore(root=Path(root))
        print((await reopened.get("sample")).media_type)


if __name__ == "__main__":
    asyncio.run(main())
