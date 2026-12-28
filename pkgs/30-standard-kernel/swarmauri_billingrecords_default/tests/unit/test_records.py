"""Check registration, inheritance and provider payload compatibility."""

import inspect
from importlib.metadata import distribution

import pytest
import swarmauri_base.billing as bases
import swarmauri_billingrecords_default as records
import swarmauri_core.billing as contracts
from pydantic import ValidationError
from swarmauri_base.ComponentBase import ComponentBase

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,namespace,kwargs",
    [
        (
            "ProductRef",
            "swarmauri.billing_product_refs",
            {"provider": "demo", "id": "demo"},
        ),
        (
            "PriceRef",
            "swarmauri.billing_price_refs",
            {"provider": "demo", "id": "demo"},
        ),
        (
            "CheckoutIntentRef",
            "swarmauri.billing_checkout_intent_refs",
            {"provider": "demo", "id": "demo"},
        ),
        (
            "PaymentRef",
            "swarmauri.billing_payment_refs",
            {"provider": "demo", "id": "demo"},
        ),
        (
            "CustomerRef",
            "swarmauri.billing_customer_refs",
            {"provider": "demo", "id": "demo"},
        ),
        (
            "PaymentMethodRef",
            "swarmauri.billing_payment_method_refs",
            {"provider": "demo", "id": "demo", "type": "external"},
        ),
        (
            "BalanceRef",
            "swarmauri.billing_balance_refs",
            {"provider": "demo", "snapshot_id": "demo"},
        ),
        (
            "WebhookEventRef",
            "swarmauri.billing_webhook_event_refs",
            {"provider": "demo", "event_id": "demo", "type": "external"},
        ),
        ("ProductSpec", "swarmauri.billing_product_specs", {}),
        ("PriceSpec", "swarmauri.billing_price_specs", {}),
        ("CheckoutRequest", "swarmauri.billing_checkout_requests", {}),
        (
            "PaymentIntentRequest",
            "swarmauri.billing_payment_intent_requests",
            {},
        ),
        (
            "SubscriptionItemSpec",
            "swarmauri.billing_subscription_item_specs",
            {"price_id": "demo"},
        ),
        ("SubscriptionSpec", "swarmauri.billing_subscription_specs", {}),
        (
            "InvoiceLineItemSpec",
            "swarmauri.billing_invoice_line_item_specs",
            {},
        ),
        ("InvoiceSpec", "swarmauri.billing_invoice_specs", {}),
        (
            "SplitEntrySpec",
            "swarmauri.billing_split_entry_specs",
            {"account": "demo", "share": 0.5},
        ),
        ("SplitSpec", "swarmauri.billing_split_specs", {"type": "external"}),
        ("RefundRequest", "swarmauri.billing_refund_requests", {}),
        ("CustomerSpec", "swarmauri.billing_customer_specs", {}),
        (
            "PaymentMethodSpec",
            "swarmauri.billing_payment_method_specs",
            {"type": "external"},
        ),
        ("PayoutRequest", "swarmauri.billing_payout_requests", {}),
        ("TransferRequest", "swarmauri.billing_transfer_requests", {}),
        ("ReportRequest", "swarmauri.billing_report_requests", {}),
        ("CouponSpec", "swarmauri.billing_coupon_specs", {}),
        ("PromotionSpec", "swarmauri.billing_promotion_specs", {}),
    ],
)
def test_record(name, namespace, kwargs):
    contract = getattr(contracts, "I" + name)
    base = getattr(bases, name + "Base")
    cls = getattr(records, name)
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert cls.__bases__ == (base,)
    assert cls.__mro__.count(ComponentBase) == 1
    assert not hasattr(contracts, name) and not hasattr(bases, name)
    assert contract.__abstractmethods__ >= {"to_payload"}
    if issubclass(contract, contracts.IBillingSpec):
        assert "resolve" in contract.__abstractmethods__
    (entry,) = distribution(
        "swarmauri_billingrecords_default"
    ).entry_points.select(group=namespace, name=name)
    assert entry.load() is cls
    registration = ComponentBase._registry[base.__name__]
    assert registration["model_cls"] is base
    assert registration["subtypes"][name] is cls
    item = cls(**kwargs)
    assert item.resource == item.type == name
    assert isinstance(item, contracts.IBillingRecord)
    payload = item.to_payload()
    assert payload.items() >= kwargs.items()
    assert set(payload) == {
        "type" if field == "billing_type" else field
        for field in base.billing_fields
    }
    assert cls(**payload) == item
    assert cls.model_validate_json(item.model_dump_json()) == item


@pytest.mark.parametrize(
    "parent,field,child,data",
    [
        (
            records.SubscriptionSpec,
            "items",
            records.SubscriptionItemSpec,
            {"price_id": "monthly"},
        ),
        (
            records.InvoiceSpec,
            "line_items",
            records.InvoiceLineItemSpec,
            {"amount_minor": 299},
        ),
        (
            records.SplitSpec,
            "entries",
            records.SplitEntrySpec,
            {"account": "shop", "share": 0.5},
        ),
    ],
)
def test_nested_validation(parent, field, child, data):
    for item in (parent(payload={field: [data]}), parent(**{field: [data]})):
        entry = getattr(item, field)[0]
        assert type(entry) is child
        assert item.to_payload()[field][0] == entry.to_payload()
        assert parent(**item.to_payload()) == item
        assert parent.model_validate_json(item.model_dump_json()) == item


def test_payload_defaults_and_provider_extras():
    product = records.ProductSpec(
        name="explicit",
        payload={"name": "fallback", "sku": "basic", "type": "SERVICE"},
        region="eu",
    )
    assert product.resolve("name") == "explicit"
    assert product.resolve("sku") == "basic"
    assert product.resolve("type") == "SERVICE"
    assert product.resolve("region") == "eu"
    assert product.resolve("missing", "default") == "default"
    assert product.to_payload()["region"] == "eu"
    assert (
        records.PaymentMethodSpec(payload={"type": "card"}).billing_type
        == "card"
    )
    with pytest.raises(ValidationError):
        records.SubscriptionSpec(payload={"items": [{}]})
    with pytest.raises(ValidationError):
        records.ProductRef(provider="demo")
