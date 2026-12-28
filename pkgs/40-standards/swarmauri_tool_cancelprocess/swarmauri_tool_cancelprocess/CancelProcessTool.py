from swarmauri_standard.tools.Parameter import Parameter
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.processes import IProcessBackend
from swarmauri_processrecords_default import ProcessHandle


@ComponentBase.register_type(ToolBase, "CancelProcessTool")
class CancelProcessTool(ToolBase):
    """Cancel a running process by handle."""

    name: str = "CancelProcessTool"
    description: str = "Cancel a running process by handle."
    type: Literal["CancelProcessTool"] = "CancelProcessTool"
    backend: IProcessBackend = Field(exclude=True)
    parameters: list[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="process_id",
                input_type="string",
                description="Process handle",
                required=True,
            ),
        ]
    )

    def __call__(self, process_id: str) -> dict[str, bool]:
        return {"cancelled": self.backend.cancel(ProcessHandle(process_id))}
