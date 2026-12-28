"""Regression tests for optional hooks, identity and portable data."""

from unittest.mock import patch, MagicMock
import pytest
from swarmauri_base.guardrails.GuardrailBase import GuardrailBase
from swarmauri_base.tts.JsonAudioTTSMixin import JsonAudioTTSMixin
from swarmauri_base.tts.HttpTTSMixin import HttpTTSMixin
from swarmauri_base.model_providers.ProviderEndpointBase import (
    ProviderEndpointBase,
)
from swarmauri_base.model_providers.ProviderAuthBase import ProviderAuthBase
from swarmauri_base.vectors.VectorBase import VectorBase
from swarmauri_values.vectors import Vector

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "cls,tag",
    [
        (ProviderAuthBase, "ProviderAuth"),
        (ProviderEndpointBase, "ProviderEndpoint"),
    ],
)
def test_provider_identity(cls, tag):
    restored = cls.model_validate({"resource": "ModelProvider"})
    assert restored.model_dump()["resource"] == tag
    assert cls.model_validate_json(restored.model_dump_json()).resource == tag
    with pytest.raises(ValueError):
        cls(resource="Tool")


@pytest.mark.parametrize("allowed", [True, False])
def test_admission_before_claim(allowed):
    class Rule(GuardrailBase):
        def evaluate(self, context):
            return MagicMock(allowed=allowed)

    rule = Rule()
    context = MagicMock()
    decision, claims = rule.prepare(context)
    assert decision.allowed is allowed
    assert claims == ((rule,) if allowed else ())
    for item in claims:
        assert item.claim(context) is None


@pytest.mark.asyncio
async def test_default_unary_path():
    class Unary(JsonAudioTTSMixin):
        def _speech_payload(self, text, streaming):
            return {}

    with (
        patch.object(HttpTTSMixin, "predict") as sync,
        patch.object(HttpTTSMixin, "apredict") as asynchronous,
    ):
        Unary().predict("hi")
        await Unary().apredict("hi")
        sync.assert_called_once_with("hi", "output.wav")
        asynchronous.assert_awaited_once_with("hi", "output.wav")


def test_shared_vector_arithmetic():
    left = VectorBase(value=[2**62, 2**62])
    assert left.dot(Vector(value=[4, 4])) == 2**65
    with pytest.raises(ValueError):
        left.dot(Vector(value=[1]))
