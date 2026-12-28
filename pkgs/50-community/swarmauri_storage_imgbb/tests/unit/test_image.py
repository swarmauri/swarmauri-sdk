from base64 import b64decode
from io import BytesIO
from urllib.parse import parse_qs

import httpx
import pytest
from PIL import Image
from swarmauri_storage_imgbb import ImgBBStorage


@pytest.mark.unit
def test_pillow_upload():
    def handle(req):
        form = parse_qs(req.content.decode())
        assert set(form) == {"key", "image"}
        with Image.open(BytesIO(b64decode(form["image"][0]))) as image:
            assert image.format == "PNG"
            assert image.size == (2, 1)
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": {"id": "123", "url": "https://example.test/image"},
            },
        )

    with httpx.Client(transport=httpx.MockTransport(handle)) as client:
        receipt = ImgBBStorage(api_key="key", client=client).upload_image(
            Image.new("RGB", (2, 1))
        )
        assert receipt.expiration_seconds is None
