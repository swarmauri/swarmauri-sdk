"""Billing interfaces exposed to provider implementations."""

from __future__ import annotations

from abc import ABC
from .IBalanceTransfers import IBalanceTransfers
from .IBillingProvider import IBillingProvider
from .ICustomers import ICustomers
from .IHostedCheckout import IHostedCheckout
from .IInvoicing import IInvoicing
from .IMarketplace import IMarketplace
from .IOnlinePayments import IOnlinePayments
from .IPaymentMethods import IPaymentMethods
from .IPayouts import IPayouts
from .IProductsPrices import IProductsPrices
from .IPromotions import IPromotions
from .IRefunds import IRefunds
from .IReports import IReports
from .IRisk import IRisk
from .ISubscriptions import ISubscriptions
from .IWebhooks import IWebhooks
from .protos import (
    BalanceRefProto,
    CheckoutIntentProto,
    CheckoutReqProto,
    CouponSpecProto,
    CustomerRefProto,
    CustomerSpecProto,
    InvoiceSpecProto,
    PaymentIntentReqProto,
    PaymentMethodRefProto,
    PaymentMethodSpecProto,
    PaymentRefProto,
    PayoutReqProto,
    PriceRefProto,
    PriceSpecProto,
    ProductRefProto,
    ProductSpecProto,
    PromotionSpecProto,
    RefundReqProto,
    ReportReqProto,
    SplitSpecProto,
    SubscriptionSpecProto,
    TransferReqProto,
    WebhookEventProto,
)

ALL_API_STRATEGIES: tuple[type[ABC], ...] = (
    IProductsPrices,
    IHostedCheckout,
    IOnlinePayments,
    ISubscriptions,
    IInvoicing,
    IMarketplace,
    IRisk,
    IRefunds,
    ICustomers,
    IPaymentMethods,
    IPayouts,
    IBalanceTransfers,
    IReports,
    IWebhooks,
    IPromotions,
)

ALL_CAPABILITIES: frozenset[str] = frozenset(
    [
        "products_prices",
        "hosted_checkout",
        "online_payments",
        "subscriptions",
        "invoicing",
        "marketplace",
        "risk",
        "refunds",
        "customers",
        "payment_methods",
        "payouts",
        "balance_transfers",
        "reports",
        "webhooks",
        "promotions",
    ]
)

__all__ = [
    "ALL_API_STRATEGIES",
    "ALL_CAPABILITIES",
    "IBalanceTransfers",
    "IBillingProvider",
    "ICustomers",
    "IHostedCheckout",
    "IInvoicing",
    "IMarketplace",
    "IOnlinePayments",
    "IPaymentMethods",
    "IPayouts",
    "IPromotions",
    "IProductsPrices",
    "IRefunds",
    "IReports",
    "IRisk",
    "ISubscriptions",
    "IWebhooks",
    "BalanceRefProto",
    "CheckoutIntentProto",
    "CheckoutReqProto",
    "CouponSpecProto",
    "CustomerRefProto",
    "CustomerSpecProto",
    "InvoiceSpecProto",
    "PaymentIntentReqProto",
    "PaymentMethodRefProto",
    "PaymentMethodSpecProto",
    "PaymentRefProto",
    "PayoutReqProto",
    "PriceRefProto",
    "PriceSpecProto",
    "ProductRefProto",
    "ProductSpecProto",
    "PromotionSpecProto",
    "RefundReqProto",
    "ReportReqProto",
    "SplitSpecProto",
    "SubscriptionSpecProto",
    "TransferReqProto",
    "WebhookEventProto",
]
