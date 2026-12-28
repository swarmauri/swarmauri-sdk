"""Legacy imports for message wire shapes owned by swarmauri_specs."""

import sys
from typing import TYPE_CHECKING

from swarmauri_specs.messages import ImageUrlContent, TextContent, contentItem

__all__ = ["ImageUrlContent", "TextContent", "contentItem"]

if sys.version_info < (3, 12) and not TYPE_CHECKING:
    # Pydantic needs the TypedDict backport on 3.11. Keep the public shapes
    # identical and adapt only the validation annotation from their fields.
    from typing_extensions import TypedDict

    _text = TypedDict("TextContent", TextContent.__annotations__)
    _image = TypedDict("ImageUrlContent", ImageUrlContent.__annotations__)
    ValidatedContent = _text | _image
else:
    ValidatedContent = contentItem
