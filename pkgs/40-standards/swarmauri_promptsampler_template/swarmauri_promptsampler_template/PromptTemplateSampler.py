from collections.abc import Sequence
from typing import Literal

from pydantic import AliasChoices, Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.prompt_samplers import PromptSamplerBase
from swarmauri_base.prompt_templates.PromptTemplateBase import (
    PromptTemplateBase,
)
from swarmauri_promptsampler_random import RandomPromptSampler


@ComponentBase.register_type(PromptSamplerBase, "PromptTemplateSampler")
class PromptTemplateSampler(RandomPromptSampler):
    """Draw trusted templates and render each with call-local variables."""

    type: Literal["PromptTemplateSampler"] = "PromptTemplateSampler"
    prompts: list[str] = Field(
        default_factory=list,
        validation_alias=AliasChoices("prompts", "templates"),
    )

    def sample_many(
        self,
        count: int,
        prompts: Sequence[str] | None = None,
        *,
        replace: bool = False,
        variables: dict[str, str] | None = None,
    ) -> list[str]:
        """Format each selection without modifying the template pool."""
        selected = super().sample_many(count, prompts, replace=replace)
        return [
            PromptTemplateBase(template=item).fill(variables or {})
            for item in selected
        ]

    def sample(
        self,
        prompts: Sequence[str] | None = None,
        *,
        variables: dict[str, str] | None = None,
    ) -> str:
        """Render one selected template."""
        return self.sample_many(1, prompts, variables=variables)[0]

    def __call__(
        self,
        prompts: Sequence[str] | None = None,
        *,
        variables: dict[str, str] | None = None,
    ) -> str:
        """Render one selected template."""
        return self.sample(prompts, variables=variables)
