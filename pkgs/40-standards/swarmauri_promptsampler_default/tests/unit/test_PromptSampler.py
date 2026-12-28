import pytest
from swarmauri_promptsampler_default import PromptSampler

pytestmark = pytest.mark.unit


def test_round_trip():
    sampler = PromptSampler(prompts=["a"])
    copy = PromptSampler.model_validate_json(sampler.model_dump_json())
    assert copy.id == sampler.id
    assert copy.resource == "PromptSampler"
    assert copy.type == "PromptSampler"
    assert copy.sample() == "a"


def test_order_and_overrides():
    s = PromptSampler(prompts=["a", "b"])
    assert s() == s.sample() == "a"
    assert s.sample_many(2) == ["a", "b"]
    assert s.sample_many(5, replace=True) == ["a", "b", "a", "b", "a"]
    assert s.sample(["x"]) == "x"
    assert s.show() == ["a", "b"]
    with pytest.raises(ValueError):
        s.sample([])


def test_collection():
    s = PromptSampler()
    s.set_prompts(("a", "b"))
    s.add_prompt("c")
    s.add_prompts(["d", "e"])
    s.remove_prompt("b")
    s.show().clear()
    assert s.show() == ["a", "c", "d", "e"]
    s.clear_prompts()
    assert s.sample_many(0) == []
    with pytest.raises(ValueError):
        s.sample()


@pytest.mark.parametrize("invalid", ["abc", b"abc", [1], {"a": "b"}])
def test_invalid(invalid):
    with pytest.raises(ValueError):
        PromptSampler(prompts=invalid)
    with pytest.raises(ValueError):
        PromptSampler().sample(invalid)


@pytest.mark.parametrize("count", [-1, True, 1.2, 3])
def test_bad_count(count):
    with pytest.raises(ValueError):
        PromptSampler(prompts=["a", "b"]).sample_many(count)
