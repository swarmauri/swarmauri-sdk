"""Policy inputs for model provider operations."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from .ModelProviderGuardrailContextBase import (
    ModelProviderGuardrailContextBase,
)


@ComponentBase.register_type(
    ModelProviderGuardrailContextBase, "ModelProviderGuardrailContext"
)
class ModelProviderGuardrailContext(ModelProviderGuardrailContextBase):
    """Policy inputs for model provider operations."""

    type: Literal["ModelProviderGuardrailContext"] = (
        "ModelProviderGuardrailContext"
    )
