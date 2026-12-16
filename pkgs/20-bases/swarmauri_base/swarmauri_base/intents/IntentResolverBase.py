"""Shared component identity for intents."""

from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.intents import IIntentResolver

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class IntentResolverBase(IIntentResolver, ComponentBase):
    """Base for host-injected IntentResolver components."""

    resource: str = Field(
        default=ResourceTypes.INTENT_RESOLVER.value, frozen=True
    )
    type: Literal["IntentResolverBase"] = "IntentResolverBase"
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="forbid")
