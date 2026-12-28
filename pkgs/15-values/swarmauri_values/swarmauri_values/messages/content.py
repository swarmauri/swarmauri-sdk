"""Shared text and image content for message variants."""

from typing import Dict, Union

from typing_extensions import TypedDict


# Define specific content types
class TextContent(TypedDict):
    type: str
    text: str


class ImageUrlContent(TypedDict):
    type: str
    image_url: str | Dict


contentItem = Union[TextContent, ImageUrlContent]
