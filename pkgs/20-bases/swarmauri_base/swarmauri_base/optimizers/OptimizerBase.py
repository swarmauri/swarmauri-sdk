from typing import Literal
from pydantic import Field
from swarmauri_core.optimizers import IOptimizer
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class OptimizerBase(IOptimizer, ComponentBase):
    resource: str = Field(default=ResourceTypes.OPTIMIZER.value, frozen=True)
    type: Literal["OptimizerBase"] = "OptimizerBase"
