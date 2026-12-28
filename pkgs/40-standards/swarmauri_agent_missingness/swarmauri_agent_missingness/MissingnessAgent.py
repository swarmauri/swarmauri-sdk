"""Agent entry points for reusable missingness evaluation."""

import asyncio
from typing import Literal
from pydantic import Field
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_evaluator_missingness import (
    DataCheck,
    WorkCheck,
    PackageCheck,
    Gap,
    MissingnessReport,
    MissingnessEvaluator,
)

__all__ = [
    "MissingnessAgent",
    "DataCheck",
    "WorkCheck",
    "PackageCheck",
    "Gap",
    "MissingnessReport",
]


@ComponentBase.register_type(AgentBase, "MissingnessAgent")
class MissingnessAgent(AgentBase):
    """Delegate typed requests to the configured evaluator."""

    type: Literal["MissingnessAgent"] = "MissingnessAgent"
    llm: None = None
    evaluator: MissingnessEvaluator = Field(
        default_factory=MissingnessEvaluator, exclude=True
    )

    def exec(
        self, input_str: DataCheck | WorkCheck | PackageCheck, llm_kwargs=None
    ) -> MissingnessReport:
        if llm_kwargs:
            raise ValueError("Missingness checks do not accept LLM options")
        return self.evaluator.evaluate(input_str)

    def evaluate_detailed(self, request):
        return self.evaluator.evaluate_detailed(request)

    async def aexec(
        self, input_str: DataCheck | WorkCheck | PackageCheck, llm_kwargs=None
    ) -> MissingnessReport:
        return await asyncio.to_thread(self.exec, input_str, llm_kwargs)
