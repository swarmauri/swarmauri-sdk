"""Logging components share identity without injecting a second logger."""

from typing import Literal, Any

from pydantic import Field

from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base._component_metadata import _ComponentMetadata


@DynamicBase.register_model()
class ObserveBase(_ComponentMetadata):
    """Share identity and codecs without inheriting logger injection."""

    type: Literal["ObserveBase"] = "ObserveBase"
    resource: str = Field(default="Observe", exclude=True)
    logger: Any = Field(default=None, exclude=True, repr=False)
