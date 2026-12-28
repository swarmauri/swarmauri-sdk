from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.GenerationResultBase import GenerationResultBase


@ComponentBase.register_type(GenerationResultBase, "GenerationResult")
class GenerationResult(GenerationResultBase):
    """Default GenerationResult implementation."""

    type: Literal["GenerationResult"] = "GenerationResult"
