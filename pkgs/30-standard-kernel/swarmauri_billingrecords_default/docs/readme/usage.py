from swarmauri_billingrecords_default import (
    SubscriptionItemSpec,
    SubscriptionSpec,
)

spec = SubscriptionSpec(
    payload={
        "customer_id": "customer-demo",
        "items": [{"price_id": "monthly"}],
    }
)
assert isinstance(spec.items[0], SubscriptionItemSpec)
assert spec.items[0].quantity == 1
assert SubscriptionSpec(**spec.to_payload()) == spec
print(spec.customer_id)
