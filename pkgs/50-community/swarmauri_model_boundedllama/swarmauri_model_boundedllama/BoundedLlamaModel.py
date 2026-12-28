from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
from pathlib import Path
from typing import Any, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.BoundedGenerationMixin import BoundedGenerationMixin
from swarmauri_base.models.ModelBase import ModelBase
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)


@ComponentBase.register_type(ModelBase, "BoundedLlamaModel")
class BoundedLlamaModel(BoundedGenerationMixin, TextGenerationModelBase):
    """Run bounded local Llama inference."""

    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    type: Literal["BoundedLlamaModel"] = "BoundedLlamaModel"
    max_retries: Literal[0] = 0

    def _load_backend(self, root: Path, config: dict) -> tuple[Any, Any, Any]:
        if config.get("model_type") != "llama":
            raise ValueError("Expected a llama checkpoint")

        import torch
        from tokenizers import Tokenizer
        from safetensors.torch import load_model
        from transformers import (
            LlamaConfig as Config,
            LlamaForCausalLM as Model,
        )

        tokenizer = Tokenizer.from_file(str(root / "tokenizer.json"))
        model = Model(Config(**config))
        load_model(
            model, str(root / "model.safetensors"), strict=True, device="cpu"
        )
        return torch, model, tokenizer
