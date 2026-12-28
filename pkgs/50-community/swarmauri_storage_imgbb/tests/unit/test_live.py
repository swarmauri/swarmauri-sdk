import os
from pathlib import Path

import httpx
import pytest
from swarmauri_storage_imgbb import ImgBBStorage


@pytest.mark.i9n
@pytest.mark.skipif(
    os.getenv("RUN_IMGBB_LIVE") != "1" or not os.getenv("IMGBB_API_KEY"),
    reason="Live ImgBB upload requires explicit opt-in and credentials",
)
def test_hosted_file():
    path = Path(__file__).parents[1] / "static/cityscape.png"
    with httpx.Client() as client:
        storage = ImgBBStorage(
            api_key=os.environ["IMGBB_API_KEY"], client=client
        )
        receipt = storage.upload_file(path, expiration=600)
        response = client.get(receipt.url)
        response.raise_for_status()
        assert response.headers["content-type"].startswith("image/")
