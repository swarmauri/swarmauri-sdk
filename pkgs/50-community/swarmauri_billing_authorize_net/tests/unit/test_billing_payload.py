import pytest
from swarmauri_billing_authorize_net import AuthorizeNetBillingProvider
from swarmauri_billingrecords_default import (
    PaymentIntentRequest,
    PaymentMethodSpec,
    PaymentRef,
)


@pytest.mark.unit
def test_provider_serializes_billing_fields_only():
    spec = PaymentMethodSpec(type="card", payload={"region": "eu"})
    assert AuthorizeNetBillingProvider._dump(spec) == {
        "type": "card",
        "payload": {"region": "eu"},
    }


@pytest.mark.unit
def test_payment_reference_factory(monkeypatch):
    """Exercise mapping conversion without calling the provider API."""
    provider = AuthorizeNetBillingProvider.model_construct()
    raw = {
        "id": "pay_1",
        "status": "pending",
        "provider": "test",
        "raw": {"amount": 100},
    }
    monkeypatch.setattr(
        AuthorizeNetBillingProvider,
        "_create_payment_intent",
        lambda self, req: raw,
    )
    result = provider.create_payment_intent(
        PaymentIntentRequest(amount_minor=100)
    )
    assert type(result) is PaymentRef
    assert result.id == "pay_1"
    assert result.raw == raw["raw"]
    assert result.status == "pending"
