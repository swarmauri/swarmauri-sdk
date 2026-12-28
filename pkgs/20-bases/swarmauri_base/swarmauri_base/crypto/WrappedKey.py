"""Carry a wrapped key and its wrapping metadata."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .WrappedKeyBase import WrappedKeyBase


@ComponentBase.register_type(WrappedKeyBase, "WrappedKey")
class WrappedKey(WrappedKeyBase):
    """Carry a wrapped key and its wrapping metadata."""

    type: Literal["WrappedKey"] = "WrappedKey"
