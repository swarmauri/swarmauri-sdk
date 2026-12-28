from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_values.messages import HumanMessage as MessageData
from swarmauri_values.messages import (
    ImageUrlContent as ImageUrlContent,
    TextContent as TextContent,
    contentItem as contentItem,
)


@ComponentBase.register_type(MessageBase, "HumanMessage")
class HumanMessage(MessageData, MessageBase):
    """Registered adapter for the portable HumanMessage."""

    @classmethod
    def from_image_file(cls, path):
        """Explicitly read a caller-selected image, never a decoded payload."""
        from swarmauri_standard.utils.base64_encoder import encode_file
        from mimetypes import guess_type

        mime = guess_type(str(path))[0]
        if not mime or not mime.startswith("image/"):
            raise ValueError("Expected an image path")
        url = f"data:{mime};base64,{encode_file(str(path))}"
        return cls(content=[{"type": "image_url", "image_url": {"url": url}}])
