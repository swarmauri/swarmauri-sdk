from typing import Literal

from pydantic import Field
from swarmauri_core.agents.IRealtimeOutputAdapter import IRealtimeOutputAdapter

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class RealtimeOutputAdapterBase(IRealtimeOutputAdapter, ComponentBase):
    """Shared identity for RealtimeOutputAdapter variants."""

    resource: str = Field(
        default=ResourceTypes.REALTIME_OUTPUT_ADAPTER.value, frozen=True
    )
    type: Literal["RealtimeOutputAdapterBase"] = "RealtimeOutputAdapterBase"
