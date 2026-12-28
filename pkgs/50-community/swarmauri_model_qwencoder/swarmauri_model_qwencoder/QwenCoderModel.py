from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
from pathlib import Path
from typing import Any, Literal
import hashlib

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.models.BoundedGenerationMixin import BoundedGenerationMixin
from swarmauri_base.models.ModelBase import ModelBase
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)

QWEN_FILES = {
    "config.json": (
        "88f9a17863c05fb313515d2ff74b1098e0c35579f99068e32beda00618508ae0"
    ),
    "tokenizer.json": (
        "c0382117ea329cdf097041132f6d735924b697924d6f6fc3945713e96ce87539"
    ),
    "model.safetensors": (
        "c1b9b30e907950516ba3c646bdf570d8084c25a6410a0cdca80cf04b11bc13a8"
    ),
}


@ComponentBase.register_type(ModelBase, "QwenCoderModel")
class QwenCoderModel(BoundedGenerationMixin, TextGenerationModelBase):
    """Run bounded local Qwen2.5-Coder inference."""

    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    type: Literal["QwenCoderModel"] = "QwenCoderModel"
    max_retries: Literal[0] = 0

    def _load_backend(self, root: Path, config: dict) -> tuple[Any, Any, Any]:
        if config.get("model_type") != "qwen2":
            raise ValueError("Expected a qwen2 checkpoint")
        for name, expected in QWEN_FILES.items():
            with (root / name).open("rb") as stream:
                if (
                    hashlib.file_digest(stream, "sha256").hexdigest()
                    != expected
                ):
                    raise ValueError("Unexpected Qwen checkpoint")

        import torch
        from tokenizers import Tokenizer
        from safetensors.torch import load_model
        from transformers import (
            Qwen2Config as Config,
            Qwen2ForCausalLM as Model,
        )

        tokenizer = Tokenizer.from_file(str(root / "tokenizer.json"))
        model = Model(Config(**config))
        load_model(
            model, str(root / "model.safetensors"), strict=True, device="cpu"
        )
        if torch.cuda.is_available():
            model.to(
                device="cuda",
                dtype=torch.bfloat16
                if torch.cuda.is_bf16_supported()
                else torch.float16,
            )
        return torch, model, tokenizer

    def model_post_init(self, context: Any) -> None:
        super().model_post_init(context)
        self._bos = None
        self._stop = frozenset({151643, 151645})

    def encode(self, packet: bytes) -> tuple[int, ...]:
        text = packet.decode("utf8")
        if "<|" in text:
            raise ValueError("Reserved control token")
        frame = (
            "<|im_start|>system\n"
            "You are a Python coding assistant.<|im_end|>\n"
            "<|im_start|>user\n" + text + "<|im_end|>\n<|im_start|>assistant\n"
        )
        return super().encode(frame.encode())
