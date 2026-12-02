import base64
from io import BytesIO

import httpx
import pytest
from PIL import Image
from swarmauri_core.image_gens.IGenImage import IGenImage
from swarmauri_core.image_gens.types import image_artifact_key
from swarmauri_storage_memory import MemoryStorageAdapter
from swarmauri_tool_generateimage import GenerateImageTool


class Model(IGenImage):
    name = "example"

    def generate_image(self, prompt, **kwargs):
        return self.result

    async def agenerate_image(self, prompt):
        raise NotImplementedError

    def batch_generate(self, prompts):
        raise NotImplementedError

    async def abatch_generate(self, prompts):
        raise NotImplementedError


@pytest.fixture
def png():
    buffer = BytesIO()
    Image.new("RGB", (8, 8), "blue").save(buffer, "PNG")
    return buffer.getvalue()


@pytest.mark.unit
@pytest.mark.parametrize("encoding", ["bytes", "base64", "url"])
def test_generate_and_store_original_image(png, encoding, monkeypatch):
    model = Model()
    model.result = [png, png]
    if encoding == "base64":
        model.result = [
            "data:image/png;base64," + base64.b64encode(png).decode()
        ]
    if encoding == "url":
        model.result = "https://images.example/output"

        def stream(method, url, **kwargs):
            assert method == "GET" and url == model.result
            assert kwargs["follow_redirects"] is False
            return httpx.Client(
                transport=httpx.MockTransport(
                    lambda request: httpx.Response(200, content=png)
                )
            ).stream(method, url)

        monkeypatch.setattr(httpx, "stream", stream)

    storage = MemoryStorageAdapter()
    tool = GenerateImageTool(
        model=model,
        storage=storage,
        scope="test",
        output=encoding,
        allowed_hosts={"images.example"},
    )
    result = tool("paint a blue square")
    assert result["status"] == "generated"
    assert len(result["artifacts"]) == (2 if encoding == "bytes" else 1)
    for artifact in result["artifacts"]:
        key = image_artifact_key("test", artifact["artifact_id"])
        assert storage.get_blob(f"{key}/image") == png
        assert artifact["media_type"] == "image/png"
        assert "https://" not in str(artifact)


@pytest.mark.unit
def test_reject_unapproved_url_and_image_limit(png):
    model = Model()
    model.result = "https://unapproved.example/output"
    tool = GenerateImageTool(
        model=model,
        storage=MemoryStorageAdapter(),
        scope="test",
        output="url",
        allowed_hosts={"images.example"},
    )
    with pytest.raises(ValueError, match="configured HTTPS hosts"):
        tool("paint a blue square")
    model.result = png
    with pytest.raises(ValueError, match="pixel limit"):
        tool.model_copy(update={"output": "bytes", "max_pixels": 1})("paint")


@pytest.mark.unit
def test_deepinfra_sdk_adapter_with_mock_transport(png):
    module = pytest.importorskip(
        "swarmauri_standard.image_gens.DeepInfraImgGenModel"
    )
    model = module.DeepInfraImgGenModel(api_key="test")
    response = {
        "images": ["data:image/png;base64," + base64.b64encode(png).decode()]
    }
    model._client.close()
    with httpx.Client(
        transport=httpx.MockTransport(
            lambda request: httpx.Response(200, json=response)
        )
    ) as client:
        model._client = client
        tool = GenerateImageTool(
            model=model,
            storage=MemoryStorageAdapter(),
            scope="test",
            output="base64",
        )
        assert tool("test")["artifacts"][0]["byte_count"] == len(png)
