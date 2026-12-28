"""Application-configured content provenance tool."""

import asyncio
from typing import Any, Literal
from pydantic import Field, InstanceOf
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.provenance import IArtifact as Artifact
from swarmauri_core.provenance import IProvenance
from collections.abc import Callable
from swarmauri_core.crypto import ICryptoKeyRef as KeyRef
from swarmauri_core.provenance import ISignedArtifact as SignedArtifact


@ComponentBase.register_type(ToolBase, "SignContentTool")
class SignContentTool(ToolBase):
    type: Literal["SignContentTool"] = "SignContentTool"
    name: Literal["SignContentTool"] = "SignContentTool"
    description: str = "Sign and store the configured artifact."
    artifact: Artifact = Field(exclude=True, repr=False)
    provider: InstanceOf[IProvenance] = Field(exclude=True, repr=False)
    claims: dict[str, Any] = Field(exclude=True, repr=False)
    resolve_key: Callable[[], KeyRef] = Field(exclude=True, repr=False)
    store: Callable[[SignedArtifact], str] = Field(exclude=True, repr=False)

    _guard_operations = {**ToolBase._guard_operations, "asign": "tool.execute"}

    def __call__(self) -> dict[str, Any]:
        return asyncio.run(self._execute())

    async def asign(self) -> dict[str, Any]:
        return await self._execute()

    async def _execute(self) -> dict[str, Any]:
        manifest = await self.provider.create(self.artifact, self.claims)
        signed = await self.provider.sign(
            self.artifact, manifest, self.resolve_key()
        )
        return {"status": "signed", "reference": self.store(signed)}
