"""Describe a key and its version history."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto import KeyDescriptorBase
from .KeyVersionInfo import KeyVersionInfo


@ComponentBase.register_type(KeyDescriptorBase, "KeyDescriptor")
class KeyDescriptor(KeyDescriptorBase):
    """Describe a key and its version history."""

    type: Literal["KeyDescriptor"] = "KeyDescriptor"
    versions: tuple[KeyVersionInfo, ...]
