import pytest
from swarmauri_promptsampler_template import PromptTemplateSampler

pytestmark = pytest.mark.unit


def test_round_trip():
    sampler = PromptTemplateSampler(prompts=["a"])
    copy = PromptTemplateSampler.model_validate_json(sampler.model_dump_json())
    assert copy.id == sampler.id
    assert copy.resource == "PromptSampler"
    assert copy.type == "PromptTemplateSampler"
    assert copy.sample() == "a"


def test_template_rendering():
    s = PromptTemplateSampler(templates=["Hello {name}", "Hi {name}"], seed=42)
    assert sorted(s.sample_many(2, variables={"name": "Sam"})) == [
        "Hello Sam",
        "Hi Sam",
    ]
    assert s(["Bye {name}"], variables={"name": "Jo"}) == "Bye Jo"
    with pytest.raises(KeyError):
        s.sample()
    assert s.show() == ["Hello {name}", "Hi {name}"]
