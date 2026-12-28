"""Regression checks for contract and compatibility call styles."""

import inspect

import pytest
from swarmauri_base.chains.ChainBase import ChainBase
from swarmauri_base.chains.ChainStepBase import ChainStepBase
from swarmauri_base.pop.PopVerifierMixin import PopVerifierBase
from swarmauri_base.prompts.PromptBase import PromptBase
from swarmauri_base.prompt_templates.PromptTemplateBase import (
    PromptTemplateBase,
)
from swarmauri_base.vector_stores.VectorStoreBase import document_keywords

pytestmark = pytest.mark.unit


def test_template_mapping_and_keywords():
    template = PromptTemplateBase(template="{left} {right}")
    assert template({"left": "a"}, right="b") == "a b"
    assert template(left="a", right="b") == "a b"
    with pytest.raises(TypeError):
        template({"left": "a"}, left="b")
    assert PromptBase(prompt="hello {name}")(name="world") == "hello world"


def test_document_keyword_compatibility():
    @document_keywords
    def update_document(self, doc_id, updated_document):
        return doc_id, updated_document

    assert update_document(None, id="a", document=1) == ("a", 1)
    assert update_document(None, doc_id="a", updated_document=1) == ("a", 1)
    with pytest.raises(TypeError):
        update_document(None, id="a", doc_id="b", document=1)


def test_step_options_are_local():
    class Chain(ChainBase):
        def remove_step(self, step):
            self.steps.remove(step)

        def execute(self, *args, **kwargs):
            return {}

    original = ChainStepBase.model_construct(key="x", kwargs={"a": 1})
    chain = Chain()
    chain.add_step(original, b=2)
    assert original.kwargs == {"a": 1}
    assert chain.steps[0].kwargs == {"a": 1, "b": 2}


def test_verifier_requires_explicit_proof_path():
    assert inspect.isabstract(PopVerifierBase)
    assert "verify_http" in PopVerifierBase.__abstractmethods__
