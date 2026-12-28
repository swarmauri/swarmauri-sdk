from typing import is_typeddict
from swarmauri_specs.messages import ImageUrlContent, TextContent, contentItem


def test_message_shapes():
    assert is_typeddict(TextContent) and is_typeddict(ImageUrlContent)
    assert TextContent.__required_keys__ == {"type", "text"}
    assert ImageUrlContent.__required_keys__ == {"type", "image_url"}
    assert contentItem == TextContent | ImageUrlContent
