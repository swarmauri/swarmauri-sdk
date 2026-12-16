"""Control a host-admitted task at cooperative boundaries."""

from abc import abstractmethod

from .IAgent import IAgent


class IExecutionAgent(IAgent):
    """A task owner with explicit supervision and bounded progress."""

    @abstractmethod
    def submit(self, objective: str) -> str: ...
    @abstractmethod
    async def advance(self, task_id: str): ...
    @abstractmethod
    async def run(self, task_id: str, *, max_steps: int = 32): ...
    @abstractmethod
    def pause(self, task_id: str): ...
    @abstractmethod
    def resume(self, task_id: str): ...
    @abstractmethod
    def stop(self, task_id: str): ...
