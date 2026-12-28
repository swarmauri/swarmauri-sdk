from typing import Any, Literal
from pydantic import Field

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.service_registries.ServiceRegistryBase import (
    ServiceRegistryBase,
)


@ComponentBase.register_type(ServiceRegistryBase, "ServiceRegistry")
class ServiceRegistry(ServiceRegistryBase):
    """
    Concrete implementation of the ServiceRegistryBase.
    """

    type: Literal["ServiceRegistry"] = "ServiceRegistry"

    services: dict[str, dict[str, Any]] = Field(default_factory=dict)

    def register_service(self, name: str, details: dict[str, Any]) -> None:
        """
        Register a new service with the given name and details.
        """
        self.services[name] = details

    def get_service(self, name: str) -> dict[str, Any] | None:
        """
        Retrieve a service by its name.
        """
        return self.services.get(name)

    def get_services_by_roles(self, roles: list[str]) -> list[str]:
        """
        Get services filtered by their roles.
        """
        return [
            name
            for name, details in self.services.items()
            if details.get("role") in roles
        ]

    def unregister_service(self, name: str) -> None:
        """
        unregister the service with the given name.
        """
        if name in self.services:
            del self.services[name]
        else:
            raise ValueError(f"Service {name} not found.")

    def update_service(self, name: str, details: dict[str, Any]) -> None:
        """
        Update the details of the service with the given name.
        """
        if name in self.services:
            self.services[name].update(details)
        else:
            raise ValueError(f"Service {name} not found.")

    def get_services(self) -> list[str]:
        """
        Get all services.
        """
        return list(self.services.keys())
