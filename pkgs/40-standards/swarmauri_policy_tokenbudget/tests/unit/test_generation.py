from swarmauri_modelcapabilities_default import ModelCapabilities
from pydantic import Field
import pytest
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)
from swarmauri_modelrecords_default import GenerationRequest
from swarmauri_policy_tokenbudget import TokenBudgetPolicy


class Probe(TextGenerationModelBase):
    capabilities: ModelCapabilities = Field(default_factory=ModelCapabilities)

    def encode(self, packet):
        return tuple(packet)

    def complete(self, ids, *, max_tokens):
        return "ok", len(ids), max_tokens


@pytest.mark.unit
def test_claim_before_dispatch(tmp_path):
    path = tmp_path / "calls.sqlite"
    model = Probe(token_policy=TokenBudgetPolicy(ledger=path))
    with pytest.raises(PermissionError):
        model.generate(GenerationRequest("a", 401))
    assert not path.exists()
    for _ in range(3):
        receipt = model.generate(GenerationRequest("a" * 600))
        assert receipt.input_tokens + receipt.output_tokens == 1000
    with pytest.raises(PermissionError):
        Probe(token_policy=TokenBudgetPolicy(ledger=path)).generate(
            GenerationRequest("x")
        )
