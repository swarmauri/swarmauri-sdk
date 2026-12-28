from swarmauri_standard.tools.Parameter import Parameter
from typing import Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_core.processes import IProcessBackend
from swarmauri_processrecords_default import ProcessHandle


@ComponentBase.register_type(ToolBase, "WriteStdinTool")
class WriteStdinTool(ToolBase):
    """Write text to an existing process or close its input."""

    name: str = "WriteStdinTool"
    description: str = "Write text to an existing process or close its input."
    type: Literal["WriteStdinTool"] = "WriteStdinTool"
    backend: IProcessBackend = Field(exclude=True)
    parameters: list[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="process_id",
                input_type="string",
                description="Process handle",
                required=True,
            ),
            Parameter(
                name="text",
                input_type="string",
                description="Text to write",
                required=False,
            ),
            Parameter(
                name="close",
                input_type="boolean",
                description="Close stdin after writing",
                required=False,
            ),
        ]
    )

    def __call__(
        self, process_id: str, text: str = "", close: bool = False
    ) -> dict[str, bool]:
        self.backend.write_stdin(
            ProcessHandle(process_id), text.encode(), close=close
        )
        return {"written": True}
