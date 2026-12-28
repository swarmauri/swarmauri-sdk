from swarmauri_standard.tools.Parameter import Parameter
from pathlib import Path
from typing import Literal
from pydantic import Field
from swarmauri_base.tools.ToolBase import ToolBase
from .service import invoke


class ReviewTool(ToolBase):
    type: Literal["ReviewTool"] = "ReviewTool"
    root: Path = Field(exclude=True)
    parameters: list[Parameter] = [
        Parameter(
            name="request",
            description="Typed review request",
            input_type="object",
            required=True,
        )
    ]

    def __call__(self, request: dict):
        return invoke(self.root, self.name, request)
