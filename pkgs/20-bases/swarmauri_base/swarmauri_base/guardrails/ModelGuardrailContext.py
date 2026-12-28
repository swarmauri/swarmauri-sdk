"""Policy inputs for model operations."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .ModelGuardrailContextBase import ModelGuardrailContextBase


@ComponentBase.register_type(
    ModelGuardrailContextBase, "ModelGuardrailContext"
)
class ModelGuardrailContext(ModelGuardrailContextBase):
    """Policy inputs for model operations."""

    type: Literal["ModelGuardrailContext"] = "ModelGuardrailContext"
