from typing import Literal

from swarmauri_base.billing import WebhookEventRefBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(WebhookEventRefBase, "WebhookEventRef")
class WebhookEventRef(WebhookEventRefBase):
    """Reference representing a parsed webhook event."""

    type: Literal["WebhookEventRef"] = "WebhookEventRef"
