"""Generate and store images through an injected SDK image model."""

from swarmauri_standard.tools.Parameter import Parameter
import base64
import json
from collections.abc import Callable, Sequence
from io import BytesIO
from typing import Any, Literal
from urllib.parse import urlsplit
from uuid import uuid4

import httpx
from PIL import Image
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.image_gens.IGenImage import IGenImage
from swarmauri_imageartifact_default import ImageArtifact
from swarmauri_base.image_gens.keys import image_artifact_key, image_batch_key
from swarmauri_core.storage.IStorageAdapter import IStorageAdapter

_MEDIA_TYPES = {"PNG": "image/png", "JPEG": "image/jpeg", "WEBP": "image/webp"}


@ComponentBase.register_type(ToolBase, "GenerateImageTool")
class GenerateImageTool(ToolBase):
    """Generate images in a storage scope selected by the application."""

    type: Literal["GenerateImageTool"] = "GenerateImageTool"
    name: Literal["GenerateImageTool"] = "GenerateImageTool"
    description: str = (
        "Generate images from a text prompt and return artifact IDs."
    )
    model: IGenImage = Field(exclude=True)
    storage: IStorageAdapter = Field(exclude=True)
    scope: str = Field(min_length=1, exclude=True)
    on_staged: Callable[[str, list[ImageArtifact]], dict[str, Any]] | None = (
        Field(default=None, exclude=True)
    )
    output: Literal["bytes", "base64", "url"] = "bytes"
    model_options: dict[str, Any] = Field(default_factory=dict)
    allowed_hosts: frozenset[str] = frozenset()
    max_bytes: int = Field(default=16 * 1024 * 1024, gt=0)
    max_pixels: int = Field(default=25_000_000, gt=0)
    max_images: int = Field(default=8, gt=0)
    timeout: float = Field(default=30, gt=0)
    parameters: list[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="prompt",
                description="Describe the image to generate.",
                input_type="string",
                required=True,
            )
        ]
    )

    def __call__(self, prompt: str) -> dict[str, Any]:
        """Generate images and make the batch visible."""
        batch_id, artifacts = self.stage(prompt)
        if self.on_staged is not None:
            return self.on_staged(batch_id, artifacts)
        self.publish(batch_id)
        return self.result(artifacts)

    def stage(self, prompt: str) -> tuple[str, list[ImageArtifact]]:
        """Store a complete image batch privately and return its references."""
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("An image prompt is required")
        if not self.model_options.keys().isdisjoint({"prompt"}):
            raise ValueError("Configure the prompt through the tool call")
        generated = self.model.generate_image(prompt, **self.model_options)
        outputs = (
            generated
            if isinstance(generated, Sequence)
            and not isinstance(generated, (str, bytes))
            else [generated]
        )
        if not outputs or len(outputs) > self.max_images:
            raise ValueError("Unexpected number of generated images")

        batch_id = uuid4().hex
        artifacts = []
        written_keys = []
        try:
            for item in outputs:
                payload = self._image_bytes(item)
                with Image.open(
                    BytesIO(payload), formats=list(_MEDIA_TYPES)
                ) as image:
                    if image.width * image.height > self.max_pixels:
                        raise ValueError(
                            "Generated image exceeds the pixel limit"
                        )
                    media_type = _MEDIA_TYPES[image.format]
                    image.verify()
                artifact = ImageArtifact(
                    artifact_id=f"{batch_id}.{uuid4().hex}",
                    media_type=media_type,
                    byte_count=len(payload),
                    provider=type(self.model).__name__,
                    model=getattr(self.model, "name", None),
                )
                key = image_artifact_key(self.scope, artifact.artifact_id)
                for suffix, data in (
                    ("image", payload),
                    (
                        "artifact.json",
                        json.dumps(artifact.to_payload()).encode(),
                    ),
                ):
                    object_key = f"{key}/{suffix}"
                    self.storage.put_blob(object_key, data)
                    written_keys.append(object_key)
                artifacts.append(artifact)
            batch_key = image_batch_key(self.scope, batch_id)
            self.storage.put_blob(
                f"{batch_key}/batch.json",
                json.dumps(
                    [artifact.to_payload() for artifact in artifacts]
                ).encode(),
            )
        except Exception:
            # A batch without a publication marker stays private.
            self._discard(written_keys)
            raise
        return batch_id, artifacts

    def _discard(self, keys: list[str]) -> None:
        """Remove partial staging data where the storage backend permits it."""
        import asyncio

        async def discard() -> None:
            for key in keys:
                try:
                    await self.storage.remove_object(key)
                except Exception:
                    continue

        asyncio.run(discard())

    def staged_artifacts(self, batch_id: str) -> list[ImageArtifact]:
        """Load staged references for an application-controlled retry."""
        key = image_batch_key(self.scope, batch_id)
        return [
            ImageArtifact(**entry)
            for entry in json.loads(self.storage.get_blob(f"{key}/batch.json"))
        ]

    def publish(self, batch_id: str) -> None:
        """Make a fully staged batch visible with a single storage write."""
        key = image_batch_key(self.scope, batch_id)
        self.storage.put_blob(f"{key}/published", b"1")

    @staticmethod
    def result(artifacts: list[ImageArtifact]) -> dict[str, Any]:
        """Build the model-facing result without including image bytes."""
        return {
            "status": "generated",
            "artifacts": [item.to_payload() for item in artifacts],
        }

    def _image_bytes(self, item: Any) -> bytes:
        if self.output == "url" and isinstance(item, str):
            return self._fetch(item)
        if self.output == "base64" and isinstance(item, str):
            item = item.partition(",")[2] if item.startswith("data:") else item
            if len(item) > ((self.max_bytes + 2) // 3) * 4:
                raise ValueError("Generated image exceeds the byte limit")
            item = base64.b64decode(item, validate=True)
        if (
            not isinstance(item, bytes)
            or not item
            or len(item) > self.max_bytes
        ):
            raise ValueError("Invalid generated image payload or size")
        return item

    def _fetch(self, url: str) -> bytes:
        # Refuse redirects so the allowlist applies to every request.
        parsed = urlsplit(url)
        if (
            parsed.scheme != "https"
            or parsed.hostname not in self.allowed_hosts
            or parsed.port not in (None, 443)
            or parsed.username is not None
            or parsed.password is not None
        ):
            raise ValueError(
                "The generated image URL is outside the configured HTTPS hosts"
            )
        with httpx.stream(
            "GET", url, timeout=self.timeout, follow_redirects=False
        ) as response:
            if response.status_code != 200:
                raise ValueError("The provider did not return an image")
            result = bytearray()
            for chunk in response.iter_bytes(chunk_size=65536):
                result.extend(chunk)
                if len(result) > self.max_bytes:
                    raise ValueError("Generated image exceeds the byte limit")
        return bytes(result)
