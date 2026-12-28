"""Common synchronous and asynchronous entry points for execution agents."""

from typing import Literal

from swarmauri_core.agents.IExecutionAgent import IExecutionAgent

from swarmauri_base.ComponentBase import ComponentBase

from .AgentBase import AgentBase


@ComponentBase.register_model()
class ExecutionAgentBase(AgentBase, IExecutionAgent):
    """Run objectives with an injected decision provider."""

    type: Literal["ExecutionAgentBase"] = "ExecutionAgentBase"
    llm: None = None
