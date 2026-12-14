import pytest
from swarmauri_promptsampler_random import RandomPromptSampler

pytestmark = pytest.mark.unit


def test_round_trip():
    sampler = RandomPromptSampler(prompts=["a"])
    copy = RandomPromptSampler.model_validate_json(sampler.model_dump_json())
    assert copy.id == sampler.id
    assert copy.resource == "PromptSampler"
    assert copy.type == "RandomPromptSampler"
    assert copy.sample() == "a"


def test_reproducible_draws():
    a, b = [
        RandomPromptSampler(prompts=list("abcdef"), seed=32) for _ in range(2)
    ]
    draws = [a.sample() for _ in range(20)]
    assert len(set(draws)) > 1
    assert draws == [b.sample() for _ in range(20)]
    assert sorted(a.sample_many(6)) == a.show()
    assert a.sample_many(3, ["a"], replace=True) == ["a"] * 3
    with pytest.raises(ValueError):
        a.sample_many(7)


def test_serialization_restarts_seeded_sequence():
    sampler = RandomPromptSampler(prompts=list("abcdef"), seed=42)
    first = sampler.sample_many(6)
    restored = RandomPromptSampler.model_validate_json(
        sampler.model_dump_json()
    )
    assert restored.seed == 42
    assert restored.sample_many(6) == first
