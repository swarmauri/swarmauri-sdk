from .IBillingRef import IBillingRef


class IPaymentRef(IBillingRef):
    """Reference to a payment intent or object."""

    id: str
    status: str | None
    amount_minor: int | None
    currency: str | None
