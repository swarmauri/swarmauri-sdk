from typing import Literal

from pydantic import Field
from swarmauri_core.agents.IRealtimeInputAdapter import IRealtimeInputAdapter

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class RealtimeInputAdapterBase(IRealtimeInputAdapter, ComponentBase):
    """Shared identity for RealtimeInputAdapter variants."""

    resource: str = Field(
        default=ResourceTypes.REALTIME_INPUT_ADAPTER.value, frozen=True
    )
    type: Literal["RealtimeInputAdapterBase"] = "RealtimeInputAdapterBase"
