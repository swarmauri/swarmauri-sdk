# File: swarmauri_core/tools/ToolBase.py

from swarmauri_base.DynamicBase import FullUnion
from abc import abstractmethod
from inspect import get_annotations
from typing import Any, Literal

from pydantic import Field, field_validator
from swarmauri_core.tools.ITool import ITool

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base.guardrails.GuardrailMixin import GuardrailMixin
from swarmauri_base.tools.ParameterBase import ParameterBase


def _parameter_tag(value):
    """Legacy recipes omit the tag on ordinary parameter dictionaries."""
    if isinstance(value, dict) and "type" not in value:
        return {**value, "type": "ParameterBase"}
    return value


@ComponentBase.register_model()
class ToolBase(GuardrailMixin, ITool, ComponentBase):
    """
    File: ToolBase.py
    Class: ToolBase

    Base class for all tools. Now supports both single‐call (__call__)
    and batch processing via `batch()`.
    """

    name: str
    description: str | None = None
    parameters: list[FullUnion[ParameterBase]] = Field(default_factory=list)
    _guard_operations = {"__call__": "tool.execute"}
    resource: str | None = Field(default=ResourceTypes.TOOL.value)
    type: Literal["ToolBase"] = "ToolBase"

    @field_validator("parameters", mode="before")
    @classmethod
    def _restore_parameters(cls, value):
        # A subclass can declare a narrower parameter schema with its own tag.
        owner = next(
            parent
            for parent in cls.__mro__
            if "parameters" in get_annotations(parent)
        )
        if owner is ToolBase and isinstance(value, (list, tuple)):
            return [_parameter_tag(item) for item in value]
        return value

    def call(self, *args, **kwargs) -> Any:
        """
        File: ToolBase.py
        Class: ToolBase
        Method: call

        Alias for __call__ to conform to ITool interface.
        """
        return self.__call__(*args, **kwargs)

    @abstractmethod
    def __call__(self, *args, **kwargs) -> Any:
        """
        File: ToolBase.py
        Class: ToolBase
        Method: __call__

        Subclasses must implement their single‐item logic here.
        """
        raise NotImplementedError(
            "Subclasses must implement the __call__ method."
        )

    def batch(self, inputs: list[Any], *args, **kwargs) -> list[Any]:
        """
        File: ToolBase.py
        Class: ToolBase
        Method: batch

        Default batch implementation: calls __call__ on each item in `inputs`.
        Subclasses can override for optimized bulk behavior.
        """
        results: list[Any] = []
        for inp in inputs:
            results.append(self.__call__(inp, **kwargs))
        return results
