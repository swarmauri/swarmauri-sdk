from typing import Any, Callable, ClassVar, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.factories.FactoryBase import FactoryBase

from swarmauri_standard.utils._get_subclasses import get_classes_from_module


@ComponentBase.register_type(FactoryBase, "Factory")
class Factory(FactoryBase):
    """
    Non-recursive factory extending FactoryBase.
    """

    type: Literal["Factory"] = "Factory"
    _resource_registry: ClassVar[dict[str, dict[str, Callable]]] = {}

    def register(
        self, resource: str, type: str, resource_class: Callable
    ) -> None:
        """
        Register a resource class under a specific resource.
        """
        # Standalone components have no corresponding kernel namespace.
        registered = self._resource_registry.setdefault(resource, {})
        if type in registered:
            raise ValueError(
                f"Type '{type}' is already registered under resource "
                f"'{resource}'."
            )

        registered[type] = resource_class

    def create(
        self, resource: str, type: str, *args: Any, **kwargs: Any
    ) -> Any:
        """
        Create an instance of the class associated with the given resource and
        type.
        """
        registered = self._resource_registry.get(resource)
        if registered is None:
            registered = get_classes_from_module(resource)
            self._resource_registry[resource] = registered
        elif type not in registered:
            # A custom registration must not hide other bundled types.
            bundled = get_classes_from_module(resource, missing_ok=True)
            for name, component in bundled.items():
                registered.setdefault(name, component)

        if type not in registered:
            raise ValueError(
                f"Type '{type}' is not registered under resource '{resource}'."
            )

        cls = registered[type]
        return cls(*args, **kwargs)
