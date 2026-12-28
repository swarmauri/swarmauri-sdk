"""Common synchronous and asynchronous entry points for execution agents."""

import asyncio
from typing import Literal

from swarmauri_core.agents.IExecutionAgent import IExecutionAgent

from swarmauri_base.ComponentBase import ComponentBase

from .AgentBase import AgentBase


_UNSET = object()


@ComponentBase.register_model()
class ExecutionAgentBase(AgentBase, IExecutionAgent):
    """Run objectives with an injected decision provider."""

    type: Literal["ExecutionAgentBase"] = "ExecutionAgentBase"
    llm: None = None

    def exec(self, input_data=_UNSET, llm_kwargs=None, *, input_str=_UNSET):
        """Accept the IAgent keyword and the historical input_str spelling."""
        if input_str is not _UNSET:
            if input_data is not _UNSET:
                raise TypeError("Supply either input_data or input_str")
            input_data = input_str
        return asyncio.run(
            self.aexec("" if input_data is _UNSET else input_data, llm_kwargs)
        )

    async def aexec(self, input_str="", llm_kwargs=None):
        if llm_kwargs:
            raise ValueError("Configure the decision provider directly")
        return await self.run(self.submit(input_str))
