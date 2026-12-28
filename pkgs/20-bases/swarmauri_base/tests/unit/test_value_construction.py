"""Check direct value constructors and fail-closed guardrail behavior."""

import pytest

from swarmauri_base.guardrails.enforcement import evaluate_all
from swarmauri_base.pop.binding import normalize_cnf

pytestmark = pytest.mark.unit


def test_record_results_have_concrete_identity():
    from swarmauri_base.guardrails import GuardrailResult
    from swarmauri_base.pop import CnfBinding
    from swarmauri_base.pop.enums import BindType

    assert normalize_cnf(
        {"jkt": "abc"}, binding_factory=CnfBinding
    ) == CnfBinding(BindType.JKT, "abc")
    assert evaluate_all(
        (), None, result_factory=GuardrailResult
    ) == GuardrailResult(False, "No policies configured for operation")


def test_key_reference_capability_requires_implementation():
    from swarmauri_core.key_providers import IKeyReferenceResolver

    from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase

    assert not hasattr(KeyProviderBase, "get_key_by_ref")
    assert not issubclass(KeyProviderBase, IKeyReferenceResolver)


def test_empty_policy_set_is_denied():
    from swarmauri_base.guardrails import GuardrailResult
    from swarmauri_base.guardrails.enforcement import (
        GuardrailDenied,
        enforce_all,
    )

    with pytest.raises(GuardrailDenied) as exc:
        enforce_all((), None, result_factory=GuardrailResult)
    assert type(exc.value.result) is GuardrailResult
    assert not exc.value.result.allowed
    with pytest.raises(PermissionError):
        enforce_all((), None)
