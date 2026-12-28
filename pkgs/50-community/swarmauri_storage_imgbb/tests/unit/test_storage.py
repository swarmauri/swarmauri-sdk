import base64
from importlib.metadata import distribution
from urllib.parse import parse_qs

import httpx
import pytest
from swarmauri_base.storage import ImageStorageBase
from swarmauri_core.storage import IImageStorage
from swarmauri_storage_imgbb import ImgBBStorage, ImageUpload, __version__

pytestmark = pytest.mark.unit


def test_discovery():
    dist = distribution("swarmauri_storage_imgbb")
    assert __version__ == dist.version
    (entry,) = dist.entry_points.select(group="swarmauri.image_storage")
    assert entry.name == "ImgBBStorage"
    assert entry.load() is ImgBBStorage
    assert issubclass(ImgBBStorage, ImageStorageBase)
    assert issubclass(ImgBBStorage, IImageStorage)


def test_base64_upload():
    def handle(request):
        assert request.method == "POST"
        assert str(request.url) == "https://api.imgbb.com/1/upload"
        assert parse_qs(request.content.decode()) == {
            "key": ["private"],
            "image": ["aGk="],
            "name": ["my image"],
            "expiration": ["60"],
        }
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": {
                    "url": "https://example.test/i",
                    "id": "123",
                    "delete_url": "secret-link",
                },
            },
        )

    with httpx.Client(transport=httpx.MockTransport(handle)) as client:
        storage = ImgBBStorage(api_key="private", client=client)
        assert storage.resource == "ImageStorage"
        assert storage.type == "ImgBBStorage"
        assert "private" not in repr(storage) + storage.model_dump_json()
        assert "client" not in storage.model_dump()
        result = storage.upload_base64(
            base64.b64encode(b"hi").decode(), name="my image", expiration=60
        )
        assert result == ImageUpload("https://example.test/i", "123", 60)
        assert "secret-link" not in repr(result)
        assert not client.is_closed


@pytest.mark.parametrize("expiration", [59, 15552001, 60.5])
def test_invalid_lifetime(expiration):
    with pytest.raises(ValueError, match="expiration"):
        ImgBBStorage(api_key="key").upload(b"image", expiration=expiration)


@pytest.mark.parametrize(
    ("status", "body", "error"),
    [
        (403, {}, httpx.HTTPStatusError),
        (200, {"success": False}, ValueError),
        (200, {"success": True, "data": {"url": "incomplete"}}, ValueError),
    ],
)
def test_errors(status, body, error):
    with httpx.Client(
        transport=httpx.MockTransport(
            lambda req: httpx.Response(status, json=body)
        )
    ) as client:
        with pytest.raises(error):
            ImgBBStorage(api_key="key", client=client).upload(b"image")
