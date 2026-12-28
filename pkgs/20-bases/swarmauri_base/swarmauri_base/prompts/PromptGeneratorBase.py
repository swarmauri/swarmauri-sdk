from collections.abc import Generator
from typing import Any, Literal, Union

from pydantic import Field
from swarmauri_core.prompts.IPrompt import IPrompt
from swarmauri_core.prompts.ITemplate import ITemplate

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class PromptGeneratorBase(IPrompt, ITemplate, ComponentBase):
    """
    A class that generates prompts based on a template and a list of variable
    sets.
    It implements the IPrompt and ITemplate interfaces.
    """

    template: str = ""
    variables: Union[list[dict[str, Any]], dict[str, Any]] = {}
    resource: str | None = Field(
        default=ResourceTypes.PROMPT.value, frozen=True
    )
    type: Literal["PromptGeneratorBase"] = "PromptGeneratorBase"

    def set_template(self, template: str) -> None:
        self.template = template

    def set_variables(
        self, variables: list[dict[str, Any]] | dict[str, Any]
    ) -> None:
        self.variables = variables

    def generate_prompt(
        self, variables: dict[str, Any] | None = None, **kwargs: Any
    ) -> str:
        """
        Generates a prompt using the provided variables if any
        else uses the next variables set in the list.
        """
        if variables is None and not kwargs:
            if isinstance(self.variables, list):
                variables = self.variables.pop(0) if self.variables else {}
            else:
                variables = self.variables
        variables = {**(variables or {}), **kwargs}
        return self.template.format(**variables)

    def __call__(self, **kwargs: Any) -> str:
        """Render a single prompt, consuming one stored row if needed."""
        return self.generate_prompt(**kwargs)

    def iter_prompts(self) -> Generator[str, None, None]:
        """Consume stored bindings one prompt at a time."""
        if isinstance(self.variables, dict):
            yield self.generate_prompt(self.variables)
            return
        while self.variables:
            yield self.generate_prompt()

    def __iter__(self):
        return self.iter_prompts()
