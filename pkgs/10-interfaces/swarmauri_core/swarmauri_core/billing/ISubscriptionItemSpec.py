from .IBillingRecord import IBillingRecord


class ISubscriptionItemSpec(IBillingRecord):
    """Individual subscription item entry."""

    price_id: str
    quantity: int
