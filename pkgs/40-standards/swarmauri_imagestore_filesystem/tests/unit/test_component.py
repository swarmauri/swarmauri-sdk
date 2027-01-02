import asyncio
import json
import traceback
from hashlib import sha256

import pytest

from swarmauri_base.image_stores import StoredImage
from swarmauri_imagestore_filesystem import FilesystemImageStore

pytestmark = pytest.mark.unit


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


def _write_payload(
    store: FilesystemImageStore, image_id: str, payload: bytes
) -> None:
    store._storage.put_blob(store._key(image_id), payload)


@pytest.mark.parametrize(
    "header",
    [
        b"not-json",
        b"null",
        b"[]",
        b"123",
        b"{}",
        b'{"version": 1, "id": "../photo", "media_type": "image/png"}',
        b'{"version": 1, "id": 5, "media_type": "image/png", "sha256": "x"}',
        b'{"version": 2, "id": "../photo", "media_type": "image/png", '
        b'"sha256": "x"}',
    ],
)
def test_corrupt_metadata_header_raises_value_error_without_image_bytes(
    tmp_path, header
):
    store = FilesystemImageStore(root=tmp_path)
    _write_payload(store, "../photo", header + b"\nSECRET_IMAGE_BYTES")

    with pytest.raises(ValueError) as excinfo:
        asyncio.run(store.get("../photo"))

    assert "SECRET_IMAGE_BYTES" not in str(excinfo.value)


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"data": "duplicate"}, "unexpected fields"),
        ({"unknown": 1}, "unexpected fields"),
        ({"version": True}, "unexpected version"),
        ({"version": 1.0}, "unexpected version"),
        ({"width": 0}, "invalid dimensions"),
        ({"height": -1}, "invalid dimensions"),
        ({"width": True}, "invalid dimensions"),
        ({"height": "2"}, "invalid dimensions"),
        ({"provenance": []}, "invalid provenance"),
        ({"media_type": "text/plain"}, "invalid image data or metadata"),
    ],
)
def test_invalid_metadata_is_rejected_without_disclosing_data(
    tmp_path, changes, message
):
    store = FilesystemImageStore(root=tmp_path)
    data = b"SECRET_IMAGE_BYTES"
    metadata = {
        "version": 1,
        "id": "photo",
        "media_type": "image/png",
        "sha256": sha256(data).hexdigest(),
        **changes,
    }
    _write_payload(
        store, "photo", json.dumps(metadata).encode() + b"\n" + data
    )
    with pytest.raises(ValueError, match=message) as error:
        asyncio.run(store.get("photo"))

    assert "SECRET_IMAGE_BYTES" not in str(error.value)
    assert "SECRET_IMAGE_BYTES" not in "".join(
        traceback.format_exception(error.value)
    )


def test_empty_image_is_rejected_before_checksum_verification(tmp_path):
    store = FilesystemImageStore(root=tmp_path)
    header = json.dumps(
        {"version": 1, "id": "photo", "media_type": "image/png", "sha256": "x"}
    ).encode()
    _write_payload(store, "photo", header + b"\n")
    with pytest.raises(ValueError, match="invalid image data or metadata"):
        asyncio.run(store.get("photo"))


def test_missing_separator_and_unexpected_id_still_fail(tmp_path):
    store = FilesystemImageStore(root=tmp_path)
    _write_payload(store, "../photo", b"no-separator-bytes")
    with pytest.raises(ValueError, match="missing its metadata header"):
        asyncio.run(store.get("../photo"))

    header = json.dumps(
        {"version": 1, "id": "other", "media_type": "image/png", "sha256": "x"}
    ).encode()
    _write_payload(store, "../photo", header + b"\nSECRET_IMAGE_BYTES")
    with pytest.raises(ValueError, match="unexpected id"):
        asyncio.run(store.get("../photo"))


def test_changed_payload_with_original_checksum_fails(tmp_path):
    async def exercise():
        store = FilesystemImageStore(root=tmp_path)
        image = StoredImage("../photo", b"original", "image/png")
        await store.put(image)
        key = store._key(image.id)
        payload = await asyncio.to_thread(store._storage.get_blob, key)
        header, _, _ = payload.partition(b"\n")
        await asyncio.to_thread(
            store._storage.put_blob, key, header + b"\ntampered"
        )
        with pytest.raises(ValueError, match="failed content verification"):
            await store.get(image.id)

    asyncio.run(exercise())
