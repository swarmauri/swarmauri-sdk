"""Describe a single key version."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto import KeyVersionInfoBase


@ComponentBase.register_type(KeyVersionInfoBase, "KeyVersionInfo")
class KeyVersionInfo(KeyVersionInfoBase):
    """Describe a single key version."""

    type: Literal["KeyVersionInfo"] = "KeyVersionInfo"
