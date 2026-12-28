"""Shared component identity for decisions."""

from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.decisions import IDecisionProvider

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class DecisionProviderBase(IDecisionProvider, ComponentBase):
    """Base for host-injected DecisionProvider components."""

    resource: str = Field(
        default=ResourceTypes.DECISION_PROVIDER.value, frozen=True
    )
    type: Literal["DecisionProviderBase"] = "DecisionProviderBase"
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="forbid")
