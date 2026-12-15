from random import Random
from typing import Literal

from pydantic import Field, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.prompt_samplers import PromptSamplerBase


@ComponentBase.register_type(PromptSamplerBase, "RandomPromptSampler")
class RandomPromptSampler(PromptSamplerBase):
    """Draw uniformly using an independent, optionally seeded generator."""

    type: Literal["RandomPromptSampler"] = "RandomPromptSampler"
    seed: int | None = Field(default=None, frozen=True)
    _rng: Random = PrivateAttr()

    def model_post_init(self, context: object) -> None:
        super().model_post_init(context)
        self._rng = Random(self.seed)

    def _select(self, pool: list[str], count: int, replace: bool) -> list[str]:
        if replace:
            return self._rng.choices(pool, k=count)
        return self._rng.sample(pool, count)
