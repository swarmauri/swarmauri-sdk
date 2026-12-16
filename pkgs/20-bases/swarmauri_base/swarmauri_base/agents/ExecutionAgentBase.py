"""Common synchronous and asynchronous entry points for execution agents."""

import asyncio
from typing import Literal

from swarmauri_core.agents.IExecutionAgent import IExecutionAgent

from swarmauri_base.ComponentBase import ComponentBase

from .AgentBase import AgentBase


@ComponentBase.register_model()
class ExecutionAgentBase(AgentBase, IExecutionAgent):
    """Run objectives with an injected decision provider instead of requiring a model."""

    type: Literal["ExecutionAgentBase"] = "ExecutionAgentBase"
    llm: None = None

    def exec(self, input_str="", llm_kwargs=None):
        return asyncio.run(self.aexec(input_str, llm_kwargs))

    async def aexec(self, input_str="", llm_kwargs=None):
        if llm_kwargs:
            raise ValueError("Configure the decision provider directly")
        return await self.run(self.submit(input_str))
