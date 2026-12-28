from pydantic import Field

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


from swarmauri_values.tools import Parameter as ParameterData


@ComponentBase.register_model()
class ParameterBase(ParameterData, ComponentBase):
    """Compatibility adapter for registered Parameter components."""

    resource: str | None = Field(default=ResourceTypes.PARAMETER.value)
    input_type: str
    type: str = "ComponentBase"
