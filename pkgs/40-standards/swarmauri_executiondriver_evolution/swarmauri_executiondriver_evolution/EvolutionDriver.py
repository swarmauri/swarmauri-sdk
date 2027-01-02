from typing import Literal, Annotated
from collections.abc import Callable, Awaitable
from pydantic import SkipValidation
from swarmauri_core.evolution.IEvolutionEngine import IEvolutionEngine
from swarmauri_base.evolution.session import Work, Answer, Experiment
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.executions.ExecutionDriverBase import ExecutionDriverBase
from swarmauri_base.evolution.session import State, Step
from swarmauri_core.executions import IExecutionSnapshot
from swarmauri_values.executions import (
    ExecutionCapabilities,
    DriverStep,
)
import asyncio


@ComponentBase.register_type(ExecutionDriverBase, "EvolutionDriver")
class EvolutionDriver(ExecutionDriverBase):
    """Host-bound callbacks stay outside the serialized execution snapshot."""

    type: Literal["EvolutionDriver"] = "EvolutionDriver"
    engine: Annotated[IEvolutionEngine[Step, State], SkipValidation] = Field(
        exclude=True
    )
    experiment: Annotated[Experiment, SkipValidation] = Field(exclude=True)
    evaluate_work: Callable[[Work], Awaitable[Answer]] = Field(exclude=True)

    def supports(self) -> ExecutionCapabilities:
        return ExecutionCapabilities()

    async def step(self, snapshot: IExecutionSnapshot) -> DriverStep:
        state = State.restore(snapshot.state["evolution"])
        if (
            state.run != self.experiment.run
            or state.design != self.experiment.identity()
        ):
            raise ValueError("Unexpected run")
        answers = await asyncio.gather(
            *(self.evaluate_work(w) for w in state.ask())
        )
        result = self.engine.step(Step(self.experiment, state, tuple(answers)))
        return DriverStep(
            {"evolution": result.checkpoint()},
            completed=bool(result.reason),
            result=[r.id for r in result.scores],
        )
