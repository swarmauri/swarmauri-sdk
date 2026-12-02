"""Compose image generation and signing behind a shared publication policy."""

from threading import Lock
from typing import Any, Literal

from pydantic import Field, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.toolkits.ToolkitBase import ToolkitBase
from swarmauri_core.image_gens.types import ImageArtifact
from swarmauri_tool_generateimage import GenerateImageTool
from swarmauri_tool_signimage import SignImageTool


@ComponentBase.register_type(ToolkitBase, "ImageToolkit")
class ImageToolkit(ToolkitBase):
    """Apply the signing policy before releasing generated images."""

    type: Literal["ImageToolkit"] = "ImageToolkit"
    generate_tool: GenerateImageTool = Field(exclude=True)
    sign_tool: SignImageTool = Field(exclude=True)
    signing_policy: Literal["agent_decides", "always"] = Field(
        default="agent_decides", frozen=True
    )
    _publication_lock: Lock = PrivateAttr(default_factory=Lock)

    def model_post_init(self, context: Any) -> None:
        if (
            self.generate_tool.storage is not self.sign_tool.storage
            or self.generate_tool.scope != self.sign_tool.scope
        ):
            raise ValueError(
                "Image tools must share the same storage instance and scope"
            )
        generate = self.generate_tool.model_copy(
            update={
                "on_staged": self._sign_and_publish
                if self.signing_policy == "always"
                else None
            }
        )
        self.generate_tool = generate
        self.tools = {
            generate.name: generate,
            self.sign_tool.name: self.sign_tool,
        }

    def _sign_and_publish(
        self, batch_id: str, artifacts: list[ImageArtifact]
    ) -> dict[str, Any]:
        with self._publication_lock:
            try:
                signatures = [
                    self.sign_tool.sign_staged(item.artifact_id)
                    for item in artifacts
                ]
                self.generate_tool.publish(batch_id)
            except Exception:
                return {"status": "signing_failed", "retry_batch_id": batch_id}
        return {
            "status": "signed",
            "artifacts": self.generate_tool.result(artifacts)["artifacts"],
            "signatures": signatures,
        }

    def retry_signing(self, batch_id: str) -> dict[str, Any]:
        """Retry signing a previously staged batch without generating again."""
        if self.signing_policy != "always":
            raise ValueError("Batch retry requires the always policy")
        return self._sign_and_publish(
            batch_id, self.generate_tool.staged_artifacts(batch_id)
        )

    def read_image(self, artifact_id: str) -> bytes:
        """Read the original bytes of a published image in this scope."""
        key = self.sign_tool.require_published(artifact_id)
        return self.generate_tool.storage.get_blob(f"{key}/image")

    def read_signature(self, artifact_id: str, signature_id: str) -> bytes:
        """Read a published image's signature file."""
        return self.sign_tool.read_signature(artifact_id, signature_id)
