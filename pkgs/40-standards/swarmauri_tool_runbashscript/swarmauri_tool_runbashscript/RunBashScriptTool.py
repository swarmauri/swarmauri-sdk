from swarmauri_standard.tools.Parameter import Parameter
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.processes import IProcessBackend
from swarmauri_processrecords_default import ProcessRequest


@ComponentBase.register_type(ToolBase, "RunBashScriptTool")
class RunBashScriptTool(ToolBase):
    """Start an explicit Bash script and return its process handle."""

    name: str = "RunBashScriptTool"
    description: str = (
        "Start an explicit Bash script and return its process handle."
    )
    type: Literal["RunBashScriptTool"] = "RunBashScriptTool"
    backend: IProcessBackend = Field(exclude=True)
    workspace: str | None = None
    parameters: list[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="script",
                input_type="string",
                description="Bash source to execute",
                required=True,
            ),
            Parameter(
                name="cwd",
                input_type="string",
                description="Working directory",
                required=False,
            ),
            Parameter(
                name="timeout",
                input_type="number",
                description="Timeout in seconds",
                required=False,
            ),
        ]
    )

    def __call__(
        self, script: str, cwd: str | None = None, timeout: float | None = None
    ) -> dict[str, str]:
        handle = self.backend.start(
            ProcessRequest(
                ("bash", "-c", script),
                cwd=cwd,
                timeout=timeout,
                workspace=self.workspace,
            )
        )
        return {"process_id": handle.id}
