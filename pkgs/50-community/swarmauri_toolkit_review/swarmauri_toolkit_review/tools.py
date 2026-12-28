from pathlib import Path
from typing import Literal
from pydantic import Field
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_base.tools.ParameterBase import ParameterBase
from .service import invoke


class ReviewTool(ToolBase):
    type: Literal["ReviewTool"] = "ReviewTool"
    root: Path = Field(exclude=True)
    parameters: list[ParameterBase] = [
        ParameterBase(
            name="request",
            description="Typed review request",
            input_type="object",
            required=True,
        )
    ]

    def __call__(self, request: dict):
        return invoke(self.root, self.name, request)
