from typing import Dict, List, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase

from swarmauri_parameter_default.Parameter import Parameter


@ComponentBase.register_type(ToolBase, "TemperatureConverterTool")
class TemperatureConverterTool(ToolBase):
    version: str = "1.0.0"
    parameters: List[Parameter] = Field(
        default_factory=lambda: [
            Parameter(
                name="from_unit",
                input_type="string",
                description=(
                    "The unit of the input temperature ('celsius', "
                    "'fahrenheit', "
                    "'kelvin')."
                ),
                required=True,
                enum=["celsius", "fahrenheit", "kelvin"],
            ),
            Parameter(
                name="to_unit",
                input_type="string",
                description=(
                    "The unit to convert the temperature to ('celsius', "
                    "'fahrenheit', 'kelvin')."
                ),
                required=True,
                enum=["celsius", "fahrenheit", "kelvin"],
            ),
            Parameter(
                name="value",
                input_type="number",
                description="The temperature value to convert.",
                required=True,
            ),
        ]
    )
    name: str = "TemperatureConverterTool"
    description: str = (
        "Converts temperatures between Celsius, Fahrenheit, and Kelvin."
    )
    type: Literal["TemperatureConverterTool"] = "TemperatureConverterTool"

    def __call__(
        self, from_unit: str, to_unit: str, value: float
    ) -> Dict[str, str] | str:
        supported_units = ("celsius", "fahrenheit", "kelvin")
        if from_unit not in supported_units or to_unit not in supported_units:
            return "Error: Unknown temperature unit."

        if from_unit == to_unit:
            return {f"temperature_in_{to_unit}": str(value)}

        pair = (from_unit, to_unit)
        if pair == ("celsius", "fahrenheit"):
            result = (value * 9 / 5) + 32
        elif pair == ("celsius", "kelvin"):
            result = value + 273.15
        elif pair == ("fahrenheit", "celsius"):
            result = (value - 32) * 5 / 9
        elif pair == ("fahrenheit", "kelvin"):
            result = (value - 32) * 5 / 9 + 273.15
        elif pair == ("kelvin", "celsius"):
            result = value - 273.15
        else:
            result = (value - 273.15) * 9 / 5 + 32

        return {f"temperature_in_{to_unit}": str(result)}
