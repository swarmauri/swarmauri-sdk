"""Default AuthorizationDecision component."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.permissions import AuthorizationDecisionBase


@ComponentBase.register_type(
    AuthorizationDecisionBase, "AuthorizationDecision"
)
class AuthorizationDecision(AuthorizationDecisionBase):
    """Return a decision without silently granting missing permissions."""

    type: Literal["AuthorizationDecision"] = "AuthorizationDecision"
