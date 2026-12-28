"""Validate implementations after Pydantic has built each class."""

from hashlib import sha256
from importlib import import_module
from inspect import isabstract

import pytest
from pydantic import ValidationError
from swarmauri_base.crypto.errors import IntegrityError

from swarmauri_base.cipher_suites.CipherSuiteBase import CipherSuiteBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.conversations import ConversationMaxSizeMixin
from swarmauri_base.crypto.validation import (
    validate_aes_gcm_nonce,
    validate_nonempty,
)
from swarmauri_base.image_gens.keys import image_artifact_key, image_batch_key

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "interface,implementation",
    [
        ("agents.IAgentConversation", "agents.AgentConversationMixin"),
        ("agents.IAgentRetrieve", "agents.AgentRetrieveMixin"),
        ("agents.IAgentSystemContext", "agents.AgentSystemContextMixin"),
        ("agents.IAgentToolkit", "agents.AgentToolMixin"),
        ("agents.IAgentVectorStore", "agents.AgentVectorStoreMixin"),
        ("chains.IChainStep", "chains.ChainStepBase"),
        ("conversations.IMaxSize", "conversations.ConversationMaxSizeMixin"),
        (
            "conversations.ISystemContext",
            "conversations.ConversationSystemContextMixin",
        ),
        ("documents.IDocument", "documents.DocumentBase"),
        ("live_models.ILiveEvent", "live_models.LiveEventBase"),
        ("live_models.ILiveInput", "live_models.LiveInputBase"),
        ("measurements.IThreshold", "measurements.MeasurementThresholdMixin"),
        ("messages.IMessage", "messages.MessageBase"),
        ("models.IModel", "models.ModelBase"),
        ("skills.ISkill", "skills.SkillBase"),
        ("tools.IParameter", "tools.ParameterBase"),
        ("vectors.IVector", "vectors.VectorBase"),
    ],
)
def test_implemented_capability(interface, implementation):
    contract = getattr(
        import_module("swarmauri_core." + interface), interface.split(".")[-1]
    )
    base = getattr(
        import_module("swarmauri_base." + implementation),
        implementation.split(".")[-1],
    )
    if implementation in {
        "documents.DocumentBase",
        "messages.MessageBase",
        "tools.ParameterBase",
        "vectors.VectorBase",
    }:
        assert base.__bases__[0].__module__.startswith("swarmauri_values.")
        assert contract in base.__bases__[0].__bases__
    else:
        assert contract in base.__bases__
    assert not isabstract(base)
    # Each data contract exposes the same field through its abstract accessor.
    # Bypass validation here so the sentinel tests identity
    # for every field type.
    for method in contract.__abstractmethods__:
        if method.startswith("get_"):
            field = method.removeprefix("get_")
            assert field in base.model_fields
            sentinel = object()
            instance = base.model_construct(**{field: sentinel})
            assert getattr(instance, method)() is sentinel
    if implementation.startswith("live_models."):
        owner = (
            implementation.removesuffix("Base") + "Data"
            if implementation.endswith("Base")
            else implementation
        )
        assert base.__module__ == "swarmauri_values." + owner
        assert not issubclass(base, ComponentBase)
        assert base.__name__ not in ComponentBase._registry
    elif implementation.endswith("Base"):
        assert base.__mro__.count(ComponentBase) == 1
        assert base.__mro__.index(contract) < base.__mro__.index(ComponentBase)


def test_size_validation():
    assert ConversationMaxSizeMixin().get_max_size() == 2
    with pytest.raises(ValidationError):
        ConversationMaxSizeMixin(max_size=1)


def test_image_key_compatibility():
    batch, image = "a" * 32, "b" * 32
    prefix = f"images/{sha256(b'scope').hexdigest()}/{batch}"
    assert image_batch_key("scope", batch) == prefix
    assert (
        image_artifact_key("scope", f"{batch}.{image}") == f"{prefix}/{image}"
    )
    for scope, ref in [
        ("", f"{batch}.{image}"),
        ("scope", batch),
        ("scope", f"{batch}.bad"),
        ("scope", f"{batch.upper()}.{image}"),
    ]:
        with pytest.raises(ValueError):
            image_artifact_key(scope, ref)


def test_validation_preserves_error_types():
    validate_nonempty(b"a", "input")
    validate_aes_gcm_nonce(bytes(12))
    with pytest.raises(IntegrityError, match="input"):
        validate_nonempty(b"", "input")
    with pytest.raises(IntegrityError, match="12 bytes"):
        validate_aes_gcm_nonce(bytes(11))


def test_lint_collects_issues_without_stopping_at_first_error():
    class Suite(CipherSuiteBase):
        def suite_id(self):
            return "lint-test"

        def normalize(self, **kwargs):
            return kwargs

        def supports(self):
            return {"ok": ["a"], "bad": ["b"], "missing": []}

        def default_alg(self, op, *, for_key=None):
            if op == "missing":
                raise ValueError("no default")
            return "a"

    assert Suite().lint() == [
        "default_alg(bad)=a not in supports()[bad]",
        "default_alg(missing) raised: ValueError('no default')",
    ]
