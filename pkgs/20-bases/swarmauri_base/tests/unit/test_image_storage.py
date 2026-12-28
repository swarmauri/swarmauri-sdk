from inspect import isabstract

import pytest
from swarmauri_core.storage import IImageStorage
from types import SimpleNamespace
from swarmauri_base.storage import ImageStorageBase


class ExampleStorage(ImageStorageBase):
    def upload(self, image, *, name=None, expiration=None):
        assert image == b"hello"
        return SimpleNamespace(
            url="https://example.test/image",
            provider_id=name,
            expiration_seconds=expiration,
        )


@pytest.mark.unit
def test_image_upload_sources(tmp_path):
    assert isabstract(ImageStorageBase)
    storage = ExampleStorage()
    assert isinstance(storage, IImageStorage)
    assert storage.model_dump()["resource"] == "ImageStorage"
    path = tmp_path / "local.jpg"
    path.write_bytes(b"hello")
    expected = SimpleNamespace(
        url="https://example.test/image",
        provider_id="test",
        expiration_seconds=60,
    )
    assert storage.upload_file(path, name="test", expiration=60) == expected
    assert (
        storage.upload_base64("aGVsbG8=", name="test", expiration=60)
        == expected
    )
    with pytest.raises(ValueError):
        storage.upload_base64("!")
