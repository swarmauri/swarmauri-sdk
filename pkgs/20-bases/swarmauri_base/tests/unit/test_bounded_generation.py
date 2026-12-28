from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from swarmauri_base.models.BoundedGenerationMixin import BoundedGenerationMixin
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)
from swarmauri_modelrecords_default import GenerationRequest


class LocalModel(BoundedGenerationMixin, TextGenerationModelBase):
    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    def _load_backend(self, root, config):
        runtime = Mock()
        runtime.inference_mode.return_value = nullcontext()
        model = Mock()
        model.eval.return_value = model
        model.config = SimpleNamespace(
            max_position_embeddings=1000,
            bos_token_id=1,
            eos_token_id=3,
            vocab_size=4,
        )
        tokenizer = Mock()
        tokenizer.encode.return_value.ids = [2]
        tokenizer.decode.return_value = "done"
        return runtime, model, tokenizer


@pytest.mark.unit
def test_counts_bos_and_stop_and_checks_cache(tmp_path):
    (tmp_path / "config.json").write_text("{}")
    model = LocalModel(checkpoint=tmp_path)
    with pytest.raises(ValueError, match="budget"):
        model.generate(GenerationRequest("hello", input_limit=1))
    model._model.assert_not_called()
    result = model._model.return_value
    result.past_key_values.get_seq_length.side_effect = [2, 3, 9]
    result.logits = {(0, -1): Mock()}
    result.logits[0, -1].argmax.return_value.item.side_effect = [2, 3]
    receipt = model.generate(GenerationRequest("hello"))
    assert (receipt.text, receipt.input_tokens, receipt.output_tokens) == (
        "done",
        2,
        2,
    )
    assert model._model.call_count == 2
    with pytest.raises(RuntimeError, match="context accounting"):
        model.generate(GenerationRequest("hello"))
