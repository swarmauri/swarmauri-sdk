"""Test shared capabilities independently of any provider registry entry."""

import inspect

import pytest

from swarmauri_core.axioms import IDissimilarity, IDivergence
from swarmauri_core.divergences.IProbabilityDivergence import (
    IProbabilityDivergence,
)
from swarmauri_core.guardrails import IGuardrail, IGuardrailHost
from swarmauri_core.metrics.IMetric import IMetric
from swarmauri_core.models import IBoundedGeneration
from swarmauri_core.tts.ITextToSpeech import ITextToSpeech

from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.LoggerMixin import LoggerMixin
from swarmauri_base.ServiceMixin import ServiceMixin
from swarmauri_base.TomlMixin import TomlMixin
from swarmauri_base.YamlMixin import YamlMixin
from swarmauri_base.divergences.mixins import (
    BregmanDivergenceMixin,
    FDivergenceMixin,
    ProbabilityValidationMixin,
)
from swarmauri_base.guardrails.GuardrailMixin import GuardrailMixin
from swarmauri_base.measurements.PairwiseMeasurementBase import (
    PairwiseMeasurementMixin,
)
from swarmauri_base.measurements.pairwise import (
    DistanceCompatibilityMixin,
    LegacyPairwiseOperationsMixin,
)
from swarmauri_base.metrics.MetricBase import MetricBase
from swarmauri_base.metrics.MetricChecksMixin import MetricChecksMixin
from swarmauri_base.models.BoundedGenerationMixin import BoundedGenerationMixin
from swarmauri_base.models.TextGenerationModelBase import (
    TextGenerationModelBase,
)
from swarmauri_base.tts.HttpTTSMixin import HttpTTSMixin
from swarmauri_base.tts.JsonAudioTTSMixin import JsonAudioTTSMixin

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "mixin, contract",
    [
        (PairwiseMeasurementMixin, IDissimilarity),
        (DistanceCompatibilityMixin, IDissimilarity),
        (LegacyPairwiseOperationsMixin, IDissimilarity),
        (MetricChecksMixin, IDissimilarity),
        (ProbabilityValidationMixin, IProbabilityDivergence),
        (FDivergenceMixin, IProbabilityDivergence),
        (BregmanDivergenceMixin, IDivergence),
        (HttpTTSMixin, ITextToSpeech),
        (JsonAudioTTSMixin, ITextToSpeech),
        (GuardrailMixin, IGuardrailHost),
        (BoundedGenerationMixin, IBoundedGeneration),
    ],
)
def test_capability_uses_core_contract(mixin, contract):
    assert contract in mixin.__mro__
    assert "resource" not in vars(mixin)
    assert "type" not in vars(mixin)


@pytest.mark.parametrize(
    "mixin", [LoggerMixin, ServiceMixin, TomlMixin, YamlMixin]
)
def test_infrastructure_has_no_provider_namespace(mixin):
    entry = DynamicBase._registry[mixin.__name__]
    assert entry["model_cls"] is mixin
    assert entry["mixin"] is True
    assert not entry["subtypes"]


def test_host_and_backend_contracts():
    assert not issubclass(GuardrailMixin, IGuardrail)
    assert not inspect.isabstract(GuardrailMixin)
    assert IBoundedGeneration in TextGenerationModelBase.__mro__
    assert {
        "encode",
        "complete",
    } <= TextGenerationModelBase.__abstractmethods__
    assert BoundedGenerationMixin.__abstractmethods__ == {"_load_backend"}


def test_provider_hooks_are_required():
    assert "_speech_payload" in HttpTTSMixin.__abstractmethods__
    assert "_generator" in FDivergenceMixin.__abstractmethods__
    assert {
        "_gradient",
        "_potential",
    } <= BregmanDivergenceMixin.__abstractmethods__


def test_metric_host_preserves_contract_and_batch_shapes():
    class Absolute(MetricChecksMixin, MetricBase):
        def distance(self, x, y):
            return abs(x - y)

    metric = Absolute()
    assert metric.required == IMetric.required
    assert metric.distances(2, [3, 4]) == [1, 2]
    assert metric.evaluate_many([1, 2], iter([3, 4])) == [[2, 3], [1, 2]]


@pytest.mark.asyncio
async def test_unary_audio_rejects_both_streams_before_request():
    class Unary(JsonAudioTTSMixin):
        def _speech_payload(self, text, streaming):
            pytest.fail("No request should be prepared")

    assert not inspect.iscoroutinefunction(ITextToSpeech.astream)
    with pytest.raises(NotImplementedError):
        Unary().stream("hi")
    with pytest.raises(NotImplementedError):
        await anext(Unary().astream("hi"))
