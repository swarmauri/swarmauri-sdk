import warnings

import pytest

from swarmauri_base.prompt_templates.PromptTemplateBase import (
    PromptTemplateBase,
)


@pytest.mark.unit
def test_call_delegates_to_fill_without_warning():
    prompt = PromptTemplateBase(template="Please find {number} items.")
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = prompt(variables={"number": 100})
    assert result == "Please find 100 items."
    assert caught == []


@pytest.mark.unit
def test_call_uses_instance_variables_without_warning():
    prompt = PromptTemplateBase(
        template="Hello {name}!", variables={"name": "World"}
    )
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = prompt()
    assert result == "Hello World!"
    assert caught == []


@pytest.mark.unit
def test_call_routes_through_fill_override():
    calls = []

    class RecordingTemplate(PromptTemplateBase):
        def fill(self, variables=None):
            calls.append(variables)
            return super().fill(variables)

    prompt = RecordingTemplate(template="Hello {name}!")
    assert prompt({"name": "World"}) == "Hello World!"
    assert calls == [{"name": "World"}]


@pytest.mark.unit
def test_generate_prompt_warns_and_renders():
    prompt = PromptTemplateBase(template="Please find {number} items.")
    with pytest.warns(
        UserWarning, match="Deprecating 'generate_prompt\\(\\)'"
    ):
        result = prompt.generate_prompt({"number": 100})
    assert result == "Please find 100 items."
