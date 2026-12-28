# Migrating billing records

Install the workspace version of `swarmauri_billingrecords_default` alongside your provider. Code that used concrete classes from `swarmauri_base.billing`, `.specs` or `.refs` now imports the same class names from the new package. Use `swarmauri_core.billing` for annotations and `swarmauri_base.billing` for the registered bases.

```python
from swarmauri_billing_mock import MockBillingProvider
from swarmauri_billingrecords_default import ProductRef, ProductSpec
from swarmauri_core.billing import IProductRef, IProductSpec

provider = MockBillingProvider(api_key="mock-key")
spec: IProductSpec = ProductSpec(payload={"name": "Starter"})
product: IProductRef = provider.create_product(spec, idempotency_key="starter-1")
assert isinstance(product, ProductRef)
assert ProductRef(**product.to_payload()) == product
```

## Payloads

Use `to_payload()` to obtain billing fields and provider extensions without SDK metadata. Use Pydantic serialization for the full component. Billing identifiers such as `ProductRef.id` remain the provider identifiers. Store credentials separately and keep raw provider responses out of logs.

`PaymentMethodSpec`, `PaymentMethodRef`, `SplitSpec` and `WebhookEventRef` use `billing_type` for the provider's value. Their constructors also accept the existing `type` wire key. The Python attribute `type` identifies the SDK component.

```python
from swarmauri_billingrecords_default import PaymentMethodSpec

method = PaymentMethodSpec(type="card")
assert method.type == "PaymentMethodSpec"
assert method.billing_type == method.to_payload()["type"] == "card"
```

Subscription items, invoice lines and split entries are validated as nested records and stored as tuples. Their JSON representation remains an array. Use `IBillingSpec.resolve()` to look up an explicit field or its payload fallback.

## Provider implementations

Mixins accept an existing reference that implements the corresponding interface. For mapping responses, declare the matching class factories on the provider. For example, a provider using `ProductsPricesMixin` sets `product_ref_factory = ProductRef` and `price_ref_factory = PriceRef` as class variables. The other factories follow the same naming rule, such as `webhook_event_ref_factory`. This keeps the base package independent of the chosen record implementation.

## Contract names

The old `swarmauri_core.billing.protos` module has been removed. The common contracts are `IBillingRecord`, `IBillingSpec` and `IBillingRef`.

| Former marker | Interface | Concrete class |
| --- | --- | --- |
| `ProductRefProto` | `IProductRef` | `ProductRef` |
| `PriceRefProto` | `IPriceRef` | `PriceRef` |
| `CheckoutIntentProto` | `ICheckoutIntentRef` | `CheckoutIntentRef` |
| `PaymentRefProto` | `IPaymentRef` | `PaymentRef` |
| `CustomerRefProto` | `ICustomerRef` | `CustomerRef` |
| `PaymentMethodRefProto` | `IPaymentMethodRef` | `PaymentMethodRef` |
| `BalanceRefProto` | `IBalanceRef` | `BalanceRef` |
| `WebhookEventProto` | `IWebhookEventRef` | `WebhookEventRef` |
| `ProductSpecProto` | `IProductSpec` | `ProductSpec` |
| `PriceSpecProto` | `IPriceSpec` | `PriceSpec` |
| `CheckoutReqProto` | `ICheckoutRequest` | `CheckoutRequest` |
| `PaymentIntentReqProto` | `IPaymentIntentRequest` | `PaymentIntentRequest` |
| `SubscriptionSpecProto` | `ISubscriptionSpec` | `SubscriptionSpec` |
| `InvoiceSpecProto` | `IInvoiceSpec` | `InvoiceSpec` |
| `SplitSpecProto` | `ISplitSpec` | `SplitSpec` |
| `RefundReqProto` | `IRefundRequest` | `RefundRequest` |
| `CustomerSpecProto` | `ICustomerSpec` | `CustomerSpec` |
| `PaymentMethodSpecProto` | `IPaymentMethodSpec` | `PaymentMethodSpec` |
| `PayoutReqProto` | `IPayoutRequest` | `PayoutRequest` |
| `TransferReqProto` | `ITransferRequest` | `TransferRequest` |
| `ReportReqProto` | `IReportRequest` | `ReportRequest` |
| `CouponSpecProto` | `ICouponSpec` | `CouponSpec` |
| `PromotionSpecProto` | `IPromotionSpec` | `PromotionSpec` |

For the three nested classes use `ISubscriptionItemSpec`, `IInvoiceLineItemSpec` and `ISplitEntrySpec`. Every concrete class has a matching registered base with the suffix `Base`.
