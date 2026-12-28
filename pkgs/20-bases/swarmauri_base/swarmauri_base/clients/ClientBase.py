from typing import Literal
from pydantic import Field
from swarmauri_core.clients.IClient import IClient
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ClientBase(IClient, ComponentBase):
    resource: str = Field(default=ResourceTypes.CLIENT.value, frozen=True)
    type: Literal["ClientBase"] = "ClientBase"
