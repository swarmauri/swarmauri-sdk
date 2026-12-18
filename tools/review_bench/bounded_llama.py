"""Offline Llama and Qwen inference. No tools or retries."""

import json
import hashlib
import os
from pathlib import Path
import sys


class BoundedLlama:
    def __init__(self, torch, model, tokenizer):
        self.torch = torch
        self.model = model.eval()
        self.tokenizer = tokenizer
        tokenizer.no_truncation()
        tokenizer.no_padding()
        cfg = model.config
        if cfg.max_position_embeddings < 1000:
            raise ValueError("Insufficient context window")
        stop = cfg.eos_token_id
        self.stop = frozenset(stop if isinstance(stop, list) else [stop])
        self.bos = cfg.bos_token_id

    def encode(self, packet):
        ids = self.tokenizer.encode(
            packet.decode("utf8"), add_special_tokens=False
        ).ids
        if self.bos is not None:
            ids.insert(0, self.bos)
        if (
            not ids
            or len(ids) > 600
            or any(
                type(i) is not int or not 0 <= i < self.model.config.vocab_size
                for i in ids
            )
        ):
            raise ValueError("Invalid input frame")
        return tuple(ids)

    def complete(self, ids, *, max_tokens, mask=None):
        if (
            type(max_tokens) is not int
            or not 1 <= max_tokens <= 400
            or type(ids) is not tuple
            or not 1 <= len(ids) <= 600
        ):
            raise ValueError("Generation exceeds hard limit")
        torch = self.torch
        tokens = []
        cache = None
        with torch.inference_mode():
            frame = torch.tensor(
                [ids], dtype=torch.long, device=self.model.device
            )
            # Exactly one prefill, then one new token per decode step.
            for _ in range(max_tokens):
                result = self.model(
                    input_ids=frame,
                    past_key_values=cache,
                    use_cache=True,
                    logits_to_keep=1,
                )
                cache = result.past_key_values
                if cache is None or cache.get_seq_length() != len(ids) + len(
                    tokens
                ):
                    raise RuntimeError("Unexpected context accounting")
                logits = result.logits[0, -1]
                token = (
                    mask.choose(logits)
                    if mask is not None
                    else int(logits.argmax().item())
                )
                tokens.append(token)
                if token in self.stop:
                    break
                frame = torch.tensor(
                    [[token]], dtype=torch.long, device=self.model.device
                )
        return (
            self.tokenizer.decode(tokens, skip_special_tokens=True),
            len(ids),
            len(tokens),
        )


def runtime(directory):
    if not (sys.flags.isolated and sys.flags.no_site):
        raise RuntimeError("Use isolated Python")
    directory = Path(directory).resolve(strict=True)
    if not directory.is_dir():
        raise ValueError("Expected trusted runtime directory")
    sys.path.append(str(directory))
    os.environ.update(
        HF_HUB_OFFLINE="1",
        TRANSFORMERS_OFFLINE="1",
        HF_HUB_DISABLE_TELEMETRY="1",
        TOKENIZERS_PARALLELISM="false",
    )
    import torch
    from tokenizers import Tokenizer
    from transformers import LlamaConfig, LlamaForCausalLM

    torch.set_num_threads(1)
    return torch, Tokenizer, LlamaConfig, LlamaForCausalLM


class QwenCoder(BoundedLlama):
    """ChatML frame for Qwen2.5-Coder-1.5B-Instruct."""

    def encode(self, packet):
        text = packet.decode("utf8")
        if "<|" in text:
            raise ValueError("Reserved control token")
        frame = (
            "<|im_start|>system\n"
            "You are a Python coding assistant.<|im_end|>\n"
            "<|im_start|>user\n" + text + "<|im_end|>\n<|im_start|>assistant\n"
        )
        return super().encode(frame.encode())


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


def load_engine(directory, checkpoint):
    torch, Tokenizer, Config, Model = runtime(directory)
    from safetensors.torch import load_model

    root = Path(checkpoint).resolve(strict=True)
    config = json.loads((root / "config.json").read_text(encoding="utf8"))
    qwen = config.get("model_type") == "qwen2"
    if qwen:
        for name, expected in QWEN_FILES.items():
            with (root / name).open("rb") as stream:
                if (
                    hashlib.file_digest(stream, "sha256").hexdigest()
                    != expected
                ):
                    raise ValueError("Unexpected Qwen checkpoint")
        from transformers import (
            Qwen2Config as Config,
            Qwen2ForCausalLM as Model,
        )

        torch.set_num_threads(4)
    elif config.get("model_type") != "llama":
        raise ValueError("Unsupported checkpoint")
    tokenizer = Tokenizer.from_file(str(root / "tokenizer.json"))
    model = Model(Config(**config))
    load_model(
        model, str(root / "model.safetensors"), strict=True, device="cpu"
    )
    if qwen:
        if torch.cuda.is_available():
            model.to(
                device="cuda",
                dtype=torch.bfloat16
                if torch.cuda.is_bf16_supported()
                else torch.float16,
            )
        engine = QwenCoder(torch, model, tokenizer)
        engine.bos = None
        engine.stop = frozenset({151643, 151645})
        return engine
    return BoundedLlama(torch, model, tokenizer)
