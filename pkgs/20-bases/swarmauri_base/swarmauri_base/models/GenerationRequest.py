from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.GenerationRequestBase import GenerationRequestBase


@ComponentBase.register_type(GenerationRequestBase, "GenerationRequest")
class GenerationRequest(GenerationRequestBase):
    """Default GenerationRequest implementation."""

    type: Literal["GenerationRequest"] = "GenerationRequest"
