from swarmauri_values.messages.content import ValidatedContent
from typing import List, Literal, Optional

from pydantic import Field

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_values.messages import (
    ImageUrlContent as ImageUrlContent,
    TextContent as TextContent,
    contentItem as contentItem,
)


@ComponentBase.register_type(MessageBase, "HumanMessage")
class HumanMessage(MessageBase):
    content: Optional[str | List[ValidatedContent]]
    role: str = Field(default="user")
    name: Optional[str] = None
    type: Literal["HumanMessage"] = "HumanMessage"

    @classmethod
    def from_image_file(cls, path):
        """Explicitly read a caller-selected image, never a decoded payload."""
        from base64 import b64encode
        from pathlib import Path
        from mimetypes import guess_type

        mime = guess_type(str(path))[0]
        if not mime or not mime.startswith("image/"):
            raise ValueError("Expected an image path")
        encoded = b64encode(Path(path).read_bytes()).decode("ascii")
        url = f"data:{mime};base64,{encoded}"
        return cls(content=[{"type": "image_url", "image_url": {"url": url}}])
