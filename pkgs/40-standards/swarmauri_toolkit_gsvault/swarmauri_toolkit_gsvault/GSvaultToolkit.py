from typing import Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.toolkits.ToolkitBase import ToolkitBase

from .tools import ACTIONS


@ComponentBase.register_type(ToolkitBase, "GSvaultToolkit")
class GSvaultToolkit(ToolkitBase):
    """Compose tools with trusted host request factories."""

    type: Literal["GSvaultToolkit"] = "GSvaultToolkit"

    @classmethod
    def compose(
        cls,
        *,
        requests,
        provider=None,
        broker=None,
        authenticator=None,
        vault=None,
    ):
        result = cls()
        for action, make in requests.items():
            tool = ACTIONS[action]
            if action == "status":
                if vault is None:
                    continue
            elif action == "authenticate":
                if authenticator is None:
                    continue
            elif broker is None or (
                action not in ("logout", "session") and provider is None
            ):
                continue
            elif hasattr(
                broker, "supports_action"
            ) and not broker.supports_action(action):
                continue
            result.add_tool(
                tool(
                    request_factory=make,
                    broker=broker,
                    provider=provider,
                    authenticator=authenticator,
                    vault=vault,
                )
            )
        return result
