"""Verify an image without exposing files or keys to the model."""

import asyncio
import json
from hashlib import sha256
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_tool_signimage import verify_image_signature


@ComponentBase.register_type(ToolBase, "VerifyImageTool")
class VerifyImageTool(ToolBase):
    """Check a Swarmauri signature against an independently trusted raw key."""

    type: Literal["VerifyImageTool"] = "VerifyImageTool"
    name: Literal["VerifyImageTool"] = "VerifyImageTool"
    description: str = "Verify the configured image and signed manifest."
    image: bytes = Field(exclude=True, repr=False, strict=True)
    signature_file: bytes = Field(exclude=True, repr=False, strict=True)
    public_key: bytes = Field(
        exclude=True, repr=False, strict=True, min_length=32, max_length=32
    )

    def __call__(self) -> dict[str, str]:
        """Return verified, invalid or verification_error."""
        return asyncio.run(self.averify())

    async def averify(self) -> dict[str, str]:
        """Return artifact details only after authenticating the manifest."""
        try:
            record = json.loads(self.signature_file)
            manifest = record["manifest"]
            artifact = manifest["artifact_id"]
            if (
                not isinstance(artifact, str)
                or not artifact
                or not isinstance(record["jws"], str)
            ):
                return {"status": "invalid"}
        except (
            ValueError,
            TypeError,
            KeyError,
            AttributeError,
            RecursionError,
        ):
            return {"status": "invalid"}
        try:
            valid = await verify_image_signature(
                self.image,
                self.signature_file,
                algorithm="EdDSA",
                verify_options={"ed_pubkeys": [self.public_key]},
            )
        except Exception:
            # Fail closed without forwarding backend diagnostics to the model.
            return {"status": "verification_error"}
        if not valid:
            return {"status": "invalid"}
        return {
            "status": "verified",
            "artifact_id": artifact,
            "sha256": sha256(self.image).hexdigest(),
            "key_sha256": sha256(self.public_key).hexdigest(),
        }
