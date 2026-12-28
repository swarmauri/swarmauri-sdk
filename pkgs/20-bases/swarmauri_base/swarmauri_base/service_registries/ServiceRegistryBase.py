from typing import Literal

from pydantic import ConfigDict, Field
from swarmauri_core.service_registries.IServiceRegistry import IServiceRegistry

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ServiceRegistryBase(IServiceRegistry, ComponentBase):
    """
    Common identity for service registries.
    """

    type: Literal["ServiceRegistryBase"] = "ServiceRegistryBase"
    resource: str | None = Field(
        default=ResourceTypes.SERVICE_REGISTRY.value, frozen=True
    )
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
