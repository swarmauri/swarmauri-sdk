from swarmauri_base.DynamicBase import FullUnion
from copy import copy
from abc import abstractmethod
from typing import Any, Literal

from pydantic import ConfigDict, Field
from swarmauri_core.chains.IChain import IChain
from swarmauri_core.chains.IChainStep import IChainStep

from swarmauri_base.chains.ChainStepBase import ChainStepBase
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ChainBase(IChain, ComponentBase):
    """
    A base implementation of the IChain interface.
    """

    steps: list[FullUnion[ChainStepBase]] = []
    resource: str | None = Field(default=ResourceTypes.CHAIN.value)
    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    type: Literal["ChainBase"] = "ChainBase"

    def add_step(self, step: IChainStep, **kwargs: Any) -> None:
        if kwargs:
            step = copy(step)
            step.kwargs = {**step.kwargs, **kwargs}
        self.steps.append(step)

    @abstractmethod
    def remove_step(self, step: ChainStepBase) -> None:
        """
        Removes an existing step from the chain. This alters the chain's
        execution sequence
        by excluding the specified step from subsequent executions of the
        chain.

        Parameters:
            step (ChainStepBase): The Callable representing the step to remove
            from the chain.
        """

        raise NotImplementedError("This is not yet implemented")

    @abstractmethod
    def execute(self, *args, **kwargs) -> dict[str, Any]:
        raise NotImplementedError("This is not yet implemented")
