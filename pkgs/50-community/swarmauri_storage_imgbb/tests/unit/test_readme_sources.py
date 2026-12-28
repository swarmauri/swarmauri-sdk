from pathlib import Path
from runpy import run_path
from urllib.parse import parse_qs
from base64 import b64decode

import httpx
import pytest


@pytest.mark.unit
def test_examples(tmp_path):
    docs = Path(__file__).parents[2] / "docs/readme"
    run_path(str(docs / "quick_start.py"))
    upload = run_path(str(docs / "usage.py"))["upload"]
    path = tmp_path / "image.png"
    path.write_bytes(b"example")

    def handle(request):
        form = parse_qs(request.content.decode())
        assert "name" not in form
        assert b64decode(form["image"][0]) == path.read_bytes()
        assert form["expiration"] == ["600"]
        return httpx.Response(
            200,
            json={
                "success": True,
                "data": {"url": "https://example.test/image", "id": "123"},
            },
        )

    with httpx.Client(transport=httpx.MockTransport(handle)) as client:
        assert upload(path, "key", client) == "https://example.test/image"
