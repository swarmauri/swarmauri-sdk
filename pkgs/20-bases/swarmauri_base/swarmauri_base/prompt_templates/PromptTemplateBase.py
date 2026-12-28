import warnings
from typing import Annotated, Literal, Union

from pydantic import Field
from swarmauri_core.prompt_templates.IPromptTemplate import IPromptTemplate

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class PromptTemplateBase(IPromptTemplate, ComponentBase):
    """
    A class for generating prompts based on a template and variables.
    Implements the IPrompt for generating prompts and ITemplate for template
    manipulation.
    """

    template: str = ""
    variables: Union[list[dict[str, str]], dict[str, str]] = {}
    resource: Annotated[
        str, resource_aliases(ResourceTypes.PROMPT_TEMPLATE.value, "Prompt")
    ] = Field(default=ResourceTypes.PROMPT_TEMPLATE.value, frozen=True)
    type: Literal["PromptTemplateBase"] = "PromptTemplateBase"

    def set_template(self, template: str) -> None:
        """
        Sets or updates the current template string.
        """
        self.template = template

    def set_variables(
        self, variables: list[dict[str, str]] | dict[str, str]
    ) -> None:
        """
        Sets or updates the variables to be substituted into the template.
        """
        self.variables = variables

    @staticmethod
    def _bindings(variables, options):
        if variables is None:
            return options or None
        if variables.keys() & options.keys():
            raise TypeError("Duplicate prompt binding")
        return {**variables, **options}

    def generate_prompt(self, variables=None, **kwargs) -> str:
        warnings.warn("Deprecating 'generate_prompt()', use `fill()`.")
        return self.fill(self._bindings(variables, kwargs))

    def fill(self, variables: dict | None = None) -> str:
        values = self.variables if variables is None else variables
        if isinstance(values, list):
            if len(values) != 1:
                raise ValueError("A single prompt requires one binding set")
            values = values[0]
        return self.template.format(**values)

    def __call__(self, variables=None, **kwargs) -> str:
        return self.fill(self._bindings(variables, kwargs))
