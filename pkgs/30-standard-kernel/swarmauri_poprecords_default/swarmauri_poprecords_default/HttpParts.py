"""Normalized HTTP request attributes used for PoP verification."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pop import HttpPartsBase


@ComponentBase.register_type(HttpPartsBase, "HttpParts")
class HttpParts(HttpPartsBase):
    """Normalized HTTP request attributes used for PoP verification."""

    type: Literal["HttpParts"] = "HttpParts"
