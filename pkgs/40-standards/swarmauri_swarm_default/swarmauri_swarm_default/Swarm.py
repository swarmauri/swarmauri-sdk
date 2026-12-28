from typing import Any, Literal, Type

from pydantic import Field
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.swarms.SwarmBase import SwarmBase


@ComponentBase.register_type(SwarmBase, "Swarm")
class Swarm(SwarmBase):
    """Concrete implementation of SwarmBase for task processing"""

    type: Literal["Swarm"] = "Swarm"
    agent_class: Type[Any] = Field(
        exclude=True, description="Agent class to use for swarm"
    )

    def _create_agent(self) -> Any:
        """Create new agent instance"""
        return self.agent_class()

    async def _execute_task(self, task: Any, agent_id: int, **kwargs) -> Any:
        agent = self.agents[agent_id]
        if isinstance(agent, AgentBase):
            return await agent.aexec(task, **kwargs)
        return await agent.process(task, **kwargs)
