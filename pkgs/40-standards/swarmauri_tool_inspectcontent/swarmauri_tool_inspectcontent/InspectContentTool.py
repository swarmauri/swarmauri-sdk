"""Application-configured content provenance tool."""

import asyncio
from typing import Any, Literal
from pydantic import Field, InstanceOf
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.provenance import IArtifact as Artifact
from swarmauri_core.provenance import IProvenance


@ComponentBase.register_type(ToolBase, "InspectContentTool")
class InspectContentTool(ToolBase):
    type: Literal["InspectContentTool"] = "InspectContentTool"
    name: Literal["InspectContentTool"] = "InspectContentTool"
    description: str = (
        "Read unverified provenance claims from a configured artifact."
    )
    artifact: Artifact = Field(exclude=True, repr=False)
    provider: InstanceOf[IProvenance] = Field(exclude=True, repr=False)
    evidence: bytes | None = Field(default=None, exclude=True, repr=False)

    _guard_operations = {
        **ToolBase._guard_operations,
        "ainspect": "tool.execute",
    }

    def __call__(self) -> dict[str, Any]:
        return asyncio.run(self._execute())

    async def ainspect(self) -> dict[str, Any]:
        return await self._execute()

    async def _execute(self) -> dict[str, Any]:
        manifest = await self.provider.inspect(
            self.artifact, evidence=self.evidence
        )
        return {
            "status": "unverified",
            "format": manifest.format,
            "manifest": manifest.data,
        }
