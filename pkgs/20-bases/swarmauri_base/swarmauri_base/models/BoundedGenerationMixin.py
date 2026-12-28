"""Shared bounded decoding for local causal language models."""

from abc import abstractmethod
from swarmauri_core.models import IBoundedGeneration
from pathlib import Path
from typing import Any
import json

from pydantic import BaseModel, PrivateAttr


class BoundedGenerationMixin(IBoundedGeneration, BaseModel):
    """Load local weights once and count all framing and stop tokens."""

    checkpoint: Path
    _torch: Any = PrivateAttr()
    _model: Any = PrivateAttr()
    _tokenizer: Any = PrivateAttr()
    _bos: int | None = PrivateAttr()
    _stop: frozenset[int] = PrivateAttr()

    @abstractmethod
    def _load_backend(self, root: Path, config: dict) -> tuple[Any, Any, Any]:
        """Return the tensor runtime, causal model and tokenizer."""

    def model_post_init(self, context: Any) -> None:
        super().model_post_init(context)
        root = self.checkpoint.resolve(strict=True)
        config = json.loads((root / "config.json").read_bytes())
        self._torch, model, self._tokenizer = self._load_backend(root, config)
        self._model = model.eval()
        self._tokenizer.no_truncation()
        self._tokenizer.no_padding()
        cfg = self._model.config
        if cfg.max_position_embeddings < 1000:
            raise ValueError("Insufficient context window")
        stop = cfg.eos_token_id
        self._stop = frozenset(stop if isinstance(stop, list) else [stop])
        self._bos = cfg.bos_token_id

    def encode(self, packet: bytes) -> tuple[int, ...]:
        ids = self._tokenizer.encode(
            packet.decode("utf8"), add_special_tokens=False
        ).ids
        if self._bos is not None:
            ids = [self._bos, *ids]
        if (
            not ids
            or len(ids) > 600
            or any(
                type(i) is not int
                or not 0 <= i < self._model.config.vocab_size
                for i in ids
            )
        ):
            raise ValueError("Invalid input frame")
        return tuple(ids)

    def complete(
        self, ids: tuple[int, ...], *, max_tokens: int, mask: Any = None
    ) -> tuple[str, int, int]:
        if (
            type(max_tokens) is not int
            or not 1 <= max_tokens <= 400
            or type(ids) is not tuple
            or not 1 <= len(ids) <= 600
            or any(
                type(i) is not int
                or not 0 <= i < self._model.config.vocab_size
                for i in ids
            )
        ):
            raise ValueError("Generation exceeds hard limit")
        torch = self._torch
        tokens = []
        cache = None
        with torch.inference_mode():
            frame = torch.tensor(
                [ids], dtype=torch.long, device=self._model.device
            )
            # Exactly one prefill, then one new token per decode step.
            for _ in range(max_tokens):
                result = self._model(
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
                if token in self._stop:
                    break
                frame = torch.tensor(
                    [[token]], dtype=torch.long, device=self._model.device
                )
        return (
            self._tokenizer.decode(tokens, skip_special_tokens=True),
            len(ids),
            len(tokens),
        )
