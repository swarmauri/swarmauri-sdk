from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.prompt_samplers import PromptSamplerBase


@ComponentBase.register_type(PromptSamplerBase, "PromptSampler")
class PromptSampler(PromptSamplerBase):
    """Take the first entries in order, cycling only when requested."""

    type: Literal["PromptSampler"] = "PromptSampler"

    def _select(self, pool: list[str], count: int, replace: bool) -> list[str]:
        rounds, tail = divmod(count, len(pool))
        return pool * rounds + pool[:tail]
