from typing import List, Literal, Optional

from pydantic import Field, field_validator
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.messages.MessageBase import MessageBase
from swarmauri_base.messages.content import (
    TextContent as TextContent,
    ImageUrlContent as ImageUrlContent,
    contentItem as contentItem,
)

from swarmauri_standard.utils.base64_encoder import encode_file, is_url


@ComponentBase.register_type(MessageBase, "HumanMessage")
class HumanMessage(MessageBase):
    content: Optional[str | List[contentItem]]
    role: str = Field(default="user")
    name: Optional[str] = None
    type: Literal["HumanMessage"] = "HumanMessage"

    @field_validator("content", mode="before")
    def validate_content(
        cls, content: Optional[str | List[contentItem]]
    ) -> Optional[str | List[contentItem]]:
        if isinstance(content, list):
            for item in content:
                image_data = item.get("image_url", {})
                url = image_data.get("url")
                if url and not (is_url(url) or url.startswith("data:")):
                    image_data["url"] = (
                        f"data:image/jpeg;base64,{encode_file(url)}"
                    )
        return content
