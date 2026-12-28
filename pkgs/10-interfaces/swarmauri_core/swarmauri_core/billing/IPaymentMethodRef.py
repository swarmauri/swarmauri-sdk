from .IBillingRef import IBillingRef


class IPaymentMethodRef(IBillingRef):
    """Reference to a payment method record."""

    id: str
    billing_type: str | None
