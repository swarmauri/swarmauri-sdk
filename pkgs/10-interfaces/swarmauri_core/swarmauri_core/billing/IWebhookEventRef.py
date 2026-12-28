from .IBillingRef import IBillingRef


class IWebhookEventRef(IBillingRef):
    """Reference representing a parsed webhook event."""

    event_id: str
    billing_type: str | None
