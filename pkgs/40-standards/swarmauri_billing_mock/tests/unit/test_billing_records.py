"""Exercise reference factories without contacting a billing service."""

import pytest
import swarmauri_billingrecords_default as records
from swarmauri_billing_mock import MockBillingProvider

pytestmark = pytest.mark.unit


def test_reference_factories():
    provider = MockBillingProvider(api_key="mock")
    product = provider.create_product(
        records.ProductSpec(name="Demo"), idempotency_key="product"
    )
    assert type(product) is records.ProductRef
    price = provider.create_price(
        product, records.PriceSpec(currency="USD"), idempotency_key="price"
    )
    assert type(price) is records.PriceRef
    assert price.product_id == product.id
    assert (
        type(provider.create_checkout(price, records.CheckoutRequest()))
        is records.CheckoutIntentRef
    )
    assert (
        type(provider.create_payment_intent(records.PaymentIntentRequest()))
        is records.PaymentRef
    )
    assert (
        type(
            provider.create_customer(
                records.CustomerSpec(), idempotency_key="customer"
            )
        )
        is records.CustomerRef
    )
    assert (
        type(
            provider.create_payment_method(
                records.PaymentMethodSpec(), idempotency_key="method"
            )
        )
        is records.PaymentMethodRef
    )
    assert type(provider.get_balance()) is records.BalanceRef
    event = provider.parse_event(b"{}", {})
    assert type(event) is records.WebhookEventRef
    assert event.billing_type == event.to_payload()["type"] == "test.event"
    with pytest.raises(ValueError, match="idempotency_key"):
        provider.create_product(records.ProductSpec(), idempotency_key=" ")


def test_typed_reference_passes_through(monkeypatch):
    provider = MockBillingProvider(api_key="mock")
    result = records.ProductRef(
        provider="mock", id="prod_1", raw={"opaque": False}
    )
    monkeypatch.setattr(
        MockBillingProvider, "_create_product", lambda *args, **kwargs: result
    )
    assert (
        provider.create_product(
            records.ProductSpec(), idempotency_key="product"
        )
        is result
    )


def test_payment_method_provider_type(monkeypatch):
    provider = MockBillingProvider(api_key="mock")
    data = {"id": "pm_1", "provider": "mock", "type": "card"}
    monkeypatch.setattr(
        MockBillingProvider,
        "_create_payment_method",
        lambda *args, **kwargs: data,
    )
    ref = provider.create_payment_method(
        records.PaymentMethodSpec(type="card"), idempotency_key="create"
    )
    assert ref.type == "PaymentMethodRef"
    assert ref.billing_type == ref.to_payload()["type"] == "card"
