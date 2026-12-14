from abc import abstractmethod
from collections.abc import Sequence
from typing import Literal

from pydantic import Field, field_validator
from swarmauri_core.prompt_samplers import IPromptSampler

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class PromptSamplerBase(IPromptSampler, ComponentBase):
    """Store candidates and validate draw requests before selection."""

    prompts: list[str] = Field(default_factory=list)
    resource: str = Field(
        default=ResourceTypes.PROMPT_SAMPLER.value, frozen=True
    )
    type: Literal["PromptSamplerBase"] = "PromptSamplerBase"

    @field_validator("prompts", mode="before")
    @classmethod
    def _validate_prompts(cls, values: Sequence[str]) -> list[str]:
        if isinstance(values, (str, bytes)) or not isinstance(
            values, Sequence
        ):
            raise ValueError("Provide a sequence of prompt strings")
        if not all(isinstance(value, str) for value in values):
            raise ValueError("Each prompt must be a string")
        return list(values)

    def set_prompts(self, prompts: Sequence[str]) -> None:
        """Replace all stored prompts."""
        self.prompts = self._validate_prompts(prompts)

    def add_prompt(self, prompt: str) -> None:
        """Append one prompt."""
        self.add_prompts([prompt])

    def add_prompts(self, prompts: Sequence[str]) -> None:
        """Append prompts in the supplied order."""
        self.prompts.extend(self._validate_prompts(prompts))

    def remove_prompt(self, prompt: str) -> None:
        """Remove the first matching entry or raise ValueError."""
        self.prompts.remove(prompt)

    def clear_prompts(self) -> None:
        """Remove every stored entry."""
        self.prompts.clear()

    def show(self) -> list[str]:
        """Return a snapshot of the stored candidates."""
        return self.prompts.copy()

    def sample(self, prompts: Sequence[str] | None = None) -> str:
        """Select a single candidate."""
        return self.sample_many(1, prompts)[0]

    def __call__(self, prompts: Sequence[str] | None = None) -> str:
        """Select one prompt."""
        return self.sample(prompts)

    def sample_many(
        self,
        count: int,
        prompts: Sequence[str] | None = None,
        *,
        replace: bool = False,
    ) -> list[str]:
        """Select a batch without changing the stored candidates."""
        if type(count) is not int or count < 0:
            raise ValueError("count must be a nonnegative integer")
        if not isinstance(replace, bool):
            raise ValueError("replace must be a boolean")
        pool = self._validate_prompts(
            self.prompts if prompts is None else prompts
        )
        if not count:
            return []
        if not pool or (not replace and count > len(pool)):
            raise ValueError("Insufficient prompts for this sample")
        return self._select(pool, count, replace)

    @abstractmethod
    def _select(self, pool: list[str], count: int, replace: bool) -> list[str]:
        """Choose from a validated, nonempty pool."""
