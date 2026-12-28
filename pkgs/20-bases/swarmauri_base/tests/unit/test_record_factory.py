"""Default record construction must produce registered concrete types."""

import importlib

import pytest

from swarmauri_base._record_factory import record_factory
from swarmauri_base.guardrails.enforcement import evaluate_all
from swarmauri_base.pop.binding import normalize_cnf

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "module,group",
    [
        (
            "swarmauri_base.crypto.CryptoKeyRefBase",
            "swarmauri.crypto_key_refs",
        ),
        (
            "swarmauri_base.conversations.CompactionPlanBase",
            "swarmauri.compaction_plans",
        ),
        (
            "swarmauri_base.processes.ProcessRequestBase",
            "swarmauri.process_requests",
        ),
        ("swarmauri_base.pop.CnfBindingBase", "swarmauri.cnf_bindings"),
        (
            "swarmauri_base.pop.PoPVerifyPolicyBase",
            "swarmauri.pop_verify_policies",
        ),
        (
            "swarmauri_base.guardrails.GuardrailResultBase",
            "swarmauri.guardrail_results",
        ),
        (
            "swarmauri_base.guardrails.AgentGuardrailContextBase",
            "swarmauri.agent_guardrail_contexts",
        ),
        (
            "swarmauri_base.guardrails.ToolGuardrailContextBase",
            "swarmauri.tool_guardrail_contexts",
        ),
        (
            "swarmauri_base.guardrails.ModelGuardrailContextBase",
            "swarmauri.model_guardrail_contexts",
        ),
        (
            "swarmauri_base.guardrails.ModelProviderGuardrailContextBase",
            "swarmauri.model_provider_guardrail_contexts",
        ),
        (
            "swarmauri_base.guardrails.PipelineGuardrailContextBase",
            "swarmauri.pipeline_guardrail_contexts",
        ),
        (
            "swarmauri_base.guardrails.WorkflowGuardrailContextBase",
            "swarmauri.workflow_guardrail_contexts",
        ),
    ],
)
def test_installed_record_factory(module, group):
    base = getattr(importlib.import_module(module), module.split(".")[-1])
    factory = record_factory(base, group)
    assert factory.__bases__ == (base,)
    assert factory.__name__ == base.__name__.removesuffix("Base")
    family = module.rsplit(".", 1)[0]
    if family in {"swarmauri_base.crypto", "swarmauri_base.guardrails"}:
        assert factory is getattr(
            importlib.import_module(family), factory.__name__
        )
    else:
        assert not factory.__module__.startswith("swarmauri_base.")


def test_record_results_have_concrete_identity():
    from swarmauri_base.guardrails import GuardrailResult
    from swarmauri_poprecords_default import CnfBinding
    from swarmauri_base.pop.enums import BindType

    assert normalize_cnf(
        {"jkt": "abc"}, binding_factory=CnfBinding
    ) == CnfBinding(BindType.JKT, "abc")
    assert evaluate_all(
        (), None, result_factory=GuardrailResult
    ) == GuardrailResult(False, "No policies configured for operation")


@pytest.mark.parametrize("count", [0, 2])
def test_ambiguous_or_missing_provider_fails_closed(monkeypatch, count):
    monkeypatch.setattr(
        "swarmauri_base._record_factory.entry_points",
        lambda **kw: [None] * count,
    )
    with pytest.raises(LookupError):
        record_factory(object, "test.missing")


def test_key_reference_capability_requires_implementation():
    from swarmauri_core.key_providers import IKeyReferenceResolver
    from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase

    assert not hasattr(KeyProviderBase, "get_key_by_ref")
    assert not issubclass(KeyProviderBase, IKeyReferenceResolver)


def test_empty_policy_set_is_denied():
    from swarmauri_base.guardrails.enforcement import (
        GuardrailDenied,
        enforce_all,
    )
    from swarmauri_base.guardrails import GuardrailResult

    with pytest.raises(GuardrailDenied) as exc:
        enforce_all((), None, result_factory=GuardrailResult)
    assert type(exc.value.result) is GuardrailResult
    assert not exc.value.result.allowed
    with pytest.raises(PermissionError):
        enforce_all((), None)
