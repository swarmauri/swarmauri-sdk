"""Logging components share identity without injecting a second logger."""

from typing import Literal, Any

from pydantic import Field

from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_model()
class ObserveBase(ComponentBase):
    """Retain the historical observer payload and suppress default logging."""

    type: Literal["ObserveBase"] = "ObserveBase"
    resource: str = Field(default="Observe", exclude=True)
    logger: Any = Field(default=None, exclude=True, repr=False)

    def model_post_init(self, context: Any) -> None:
        """Observer implementations manage their own runtime handles."""
