from abc import ABC
from typing import Annotated

from pydantic import ConfigDict, Field
from swarmauri_core.transports.i_bidirectional_stream import (
    IBidirectionalStreamClient,
)

from swarmauri_base._component_metadata import resource_aliases
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class BidirectionalStreamClientBase(
    IBidirectionalStreamClient, ComponentBase, ABC
):
    resource: Annotated[
        str,
        resource_aliases(
            ResourceTypes.CLIENT.value, "ComponentBase", "Transport"
        ),
    ] = Field(default=ResourceTypes.CLIENT.value, frozen=True)
    timeout: float = Field(default=60.0, gt=0)
    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")
