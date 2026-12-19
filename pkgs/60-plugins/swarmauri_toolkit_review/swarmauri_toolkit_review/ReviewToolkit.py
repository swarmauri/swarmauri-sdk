from pathlib import Path
from typing import Literal
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.toolkits.ToolkitBase import ToolkitBase
from .tools import ReviewTool
from .service import OPERATIONS


@ComponentBase.register_type(ToolkitBase, "ReviewToolkit")
class ReviewToolkit(ToolkitBase):
    """Read-only evaluation tools bound to one caller-approved checkout."""

    type: Literal["ReviewToolkit"] = "ReviewToolkit"
    root: Path = Field(default_factory=Path.cwd, exclude=True)

    def model_post_init(self, context):
        root = self.root.resolve(strict=True)
        self.tools = {
            name: ReviewTool(name=name, description=fn.__doc__, root=root)
            for name, fn in OPERATIONS.items()
        }
