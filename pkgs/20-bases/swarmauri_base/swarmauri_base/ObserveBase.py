"""Base class for observable SwarmAuri components."""

from typing import (
    ClassVar,
    Literal,
    TypeVar,
)

from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base._component_metadata import _ComponentMetadata

T = TypeVar("T", bound="ObserveBase")


@DynamicBase.register_model()
class ObserveBase(_ComponentMetadata):
    """Provide metadata and serialization for logging components."""

    _type: ClassVar[str] = "ObserveBase"

    # Instance-attribute type (to support deserialization)
    type: Literal["ObserveBase"] = "ObserveBase"
