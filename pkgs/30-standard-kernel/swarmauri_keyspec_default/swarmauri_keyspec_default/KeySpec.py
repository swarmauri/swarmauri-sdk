"""Parameters for key creation or import."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.key_providers import KeySpecBase


@ComponentBase.register_type(KeySpecBase, "KeySpec")
class KeySpec(KeySpecBase):
    """Parameters for key creation or import."""

    type: Literal["KeySpec"] = "KeySpec"
