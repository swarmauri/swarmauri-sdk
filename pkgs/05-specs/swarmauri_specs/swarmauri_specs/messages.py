"""Wire shapes for text and image content in a message."""

from typing import TypedDict


class TextContent(TypedDict):
    type: str
    text: str


class ImageUrlContent(TypedDict):
    type: str
    image_url: str | dict


contentItem = TextContent | ImageUrlContent
