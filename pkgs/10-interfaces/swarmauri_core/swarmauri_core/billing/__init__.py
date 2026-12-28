"""Billing interfaces exposed to provider implementations."""

from __future__ import annotations

from abc import ABC

from .IBalanceRef import IBalanceRef
from .IBalanceTransfers import IBalanceTransfers
from .IBillingProvider import IBillingProvider
from .IBillingRecord import IBillingRecord as IBillingRecord
from .IBillingRef import IBillingRef
from .IBillingSpec import IBillingSpec
from .ICheckoutIntentRef import ICheckoutIntentRef
from .ICheckoutRequest import ICheckoutRequest
from .ICouponSpec import ICouponSpec
from .ICustomerRef import ICustomerRef
from .ICustomers import ICustomers
from .ICustomerSpec import ICustomerSpec
from .IHostedCheckout import IHostedCheckout
from .IInvoiceLineItemSpec import IInvoiceLineItemSpec
from .IInvoiceSpec import IInvoiceSpec
from .IInvoicing import IInvoicing
from .IMarketplace import IMarketplace
from .IOnlinePayments import IOnlinePayments
from .IPaymentIntentRequest import IPaymentIntentRequest
from .IPaymentMethodRef import IPaymentMethodRef
from .IPaymentMethods import IPaymentMethods
from .IPaymentMethodSpec import IPaymentMethodSpec
from .IPaymentRef import IPaymentRef
from .IPayoutRequest import IPayoutRequest
from .IPayouts import IPayouts
from .IPriceRef import IPriceRef
from .IPriceSpec import IPriceSpec
from .IProductRef import IProductRef
from .IProductSpec import IProductSpec
from .IProductsPrices import IProductsPrices
from .IPromotions import IPromotions
from .IPromotionSpec import IPromotionSpec
from .IRefundRequest import IRefundRequest
from .IRefunds import IRefunds
from .IReportRequest import IReportRequest
from .IReports import IReports
from .IRisk import IRisk
from .ISplitEntrySpec import ISplitEntrySpec
from .ISplitSpec import ISplitSpec
from .ISubscriptionItemSpec import ISubscriptionItemSpec
from .ISubscriptions import ISubscriptions
from .ISubscriptionSpec import ISubscriptionSpec
from .ITransferRequest import ITransferRequest
from .IWebhookEventRef import IWebhookEventRef
from .IWebhooks import IWebhooks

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
    "IBillingSpec",
    "IBillingRef",
    "ISubscriptionItemSpec",
    "IInvoiceLineItemSpec",
    "ISplitEntrySpec",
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
    "IBalanceRef",
    "ICheckoutIntentRef",
    "ICheckoutRequest",
    "ICouponSpec",
    "ICustomerRef",
    "ICustomerSpec",
    "IInvoiceSpec",
    "IPaymentIntentRequest",
    "IPaymentMethodRef",
    "IPaymentMethodSpec",
    "IPaymentRef",
    "IPayoutRequest",
    "IPriceRef",
    "IPriceSpec",
    "IProductRef",
    "IProductSpec",
    "IPromotionSpec",
    "IRefundRequest",
    "IReportRequest",
    "ISplitSpec",
    "ISubscriptionSpec",
    "ITransferRequest",
    "IWebhookEventRef",
]
