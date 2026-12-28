"""Runtime policy controls applied during PoP verification."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.pop import PoPVerifyPolicyBase


@ComponentBase.register_type(PoPVerifyPolicyBase, "PoPVerifyPolicy")
class PoPVerifyPolicy(PoPVerifyPolicyBase):
    """Runtime policy controls applied during PoP verification."""

    type: Literal["PoPVerifyPolicy"] = "PoPVerifyPolicy"
