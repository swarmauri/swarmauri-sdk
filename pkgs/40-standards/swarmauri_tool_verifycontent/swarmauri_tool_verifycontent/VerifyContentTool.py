"""Application-configured content provenance tool."""

import asyncio
from typing import Any, Literal
from pydantic import Field, InstanceOf
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.provenance import IArtifact as Artifact
from swarmauri_core.provenance import IProvenance
from swarmauri_core.provenance import IVerificationPolicy as VerificationPolicy


@ComponentBase.register_type(ToolBase, "VerifyContentTool")
class VerifyContentTool(ToolBase):
    type: Literal["VerifyContentTool"] = "VerifyContentTool"
    name: Literal["VerifyContentTool"] = "VerifyContentTool"
    description: str = (
        "Verify an artifact against an application-defined provenance policy."
    )
    artifact: Artifact = Field(exclude=True, repr=False)
    provider: InstanceOf[IProvenance] = Field(exclude=True, repr=False)
    evidence: bytes | None = Field(default=None, exclude=True, repr=False)
    policy: VerificationPolicy = Field(exclude=True, repr=False)

    _guard_operations = {
        **ToolBase._guard_operations,
        "averify": "tool.execute",
    }

    def __call__(self) -> dict[str, Any]:
        return asyncio.run(self._execute())

    async def averify(self) -> dict[str, Any]:
        return await self._execute()

    async def _execute(self) -> dict[str, Any]:
        result = await self.provider.verify(
            self.artifact, evidence=self.evidence, policy=self.policy
        )
        return {
            "status": result.status.value,
            "trusted": result.trusted,
            "findings": list(result.findings),
        }
