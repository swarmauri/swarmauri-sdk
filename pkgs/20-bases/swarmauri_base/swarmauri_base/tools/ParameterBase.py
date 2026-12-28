from typing import Literal

from pydantic import Field
from swarmauri_values.tools import Parameter as ParameterData

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ParameterBase(ParameterData, ComponentBase):
    """Compatibility adapter for registered Parameter components."""

    resource: str | None = Field(default=ResourceTypes.PARAMETER.value)
    type: Literal["ParameterBase"] = "ParameterBase"
