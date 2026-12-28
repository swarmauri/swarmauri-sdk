from abc import abstractmethod
from collections.abc import Callable
from typing import Any, Literal

from pydantic import ConfigDict, Field
from swarmauri_core.factories.IFactory import IFactory

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class FactoryBase(IFactory, ComponentBase):
    """
    Base factory class for registering and creating instances.
    """

    resource: str | None = Field(
        default=ResourceTypes.FACTORY.value, frozen=True
    )
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["FactoryBase"] = "FactoryBase"

    @abstractmethod
    def register(self, type: str, resource_class: Callable) -> None:
        """
        Register a resource class under a specific resource and type.
        """
        raise NotImplementedError(
            "register method must be implemented in derived classes."
        )

    @abstractmethod
    def create(self, type: str, *args: Any, **kwargs: Any) -> Any:
        """
        Create an instance of the class associated with the given resource and
        type.
        """
        raise NotImplementedError(
            "create method must be implemented in derived classes."
        )
