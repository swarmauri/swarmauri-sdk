import asyncio
from abc import abstractmethod
from typing import Any, Literal

from pydantic import ConfigDict, Field, PrivateAttr
from swarmauri_core.swarms.ISwarm import ISwarm

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


from swarmauri_values.swarms.SwarmStatus import SwarmStatus as SwarmStatus


_NO_TASKS = object()


@ComponentBase.register_model()
class SwarmBase(ISwarm, ComponentBase):
    """Base class for Swarm implementations"""

    model_config = ConfigDict(extra="forbid", arbitrary_types_allowed=True)
    resource: str | None = Field(
        default=ResourceTypes.SWARM.value, frozen=True
    )
    type: Literal["SwarmBase"] = "SwarmBase"

    num_agents: int = Field(default=5, gt=0, le=100)
    agent_timeout: float = Field(default=1.0, gt=0)
    max_retries: int = Field(default=3, ge=0)
    max_queue_size: int = Field(default=10, gt=0)

    _agents: list[Any] = []
    _task_queue: asyncio.Queue
    _batch_lock: asyncio.Lock = PrivateAttr(default_factory=asyncio.Lock)
    _status: dict[int, SwarmStatus] = {}

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._task_queue = asyncio.Queue(maxsize=self.max_queue_size)
        self._initialize_agents()

    def _initialize_agents(self):
        self._agents = [self._create_agent() for _ in range(self.num_agents)]
        self._status = {i: SwarmStatus.IDLE for i in range(self.num_agents)}

    @abstractmethod
    def _create_agent(self) -> Any:
        """create specific agent types"""
        raise NotImplementedError("Agent creation method not implemented")

    @property
    def agents(self) -> list[Any]:
        return self._agents

    @property
    def queue_size(self) -> int:
        return self._task_queue.qsize()

    def get_swarm_status(self) -> dict[int, SwarmStatus]:
        return self._status

    async def _process_task(self, agent_id: int, task: Any, **kwargs) -> dict:
        self._status[agent_id] = SwarmStatus.WORKING
        try:
            for attempt in range(self.max_retries + 1):
                try:
                    result = await asyncio.wait_for(
                        self._execute_task(task, agent_id, **kwargs),
                        timeout=self.agent_timeout,
                    )
                except asyncio.TimeoutError:
                    if attempt == self.max_retries:
                        raise TimeoutError("Agent timed out") from None
                else:
                    self._status[agent_id] = SwarmStatus.COMPLETED
                    return dict(
                        agent_id=agent_id,
                        status=SwarmStatus.COMPLETED,
                        result=result,
                    )
        except asyncio.CancelledError:
            self._status[agent_id] = SwarmStatus.IDLE
            raise
        except Exception as exc:
            self._status[agent_id] = SwarmStatus.FAILED
            return dict(
                agent_id=agent_id, status=SwarmStatus.FAILED, error=str(exc)
            )

    @abstractmethod
    async def _execute_task(self, task: Any, agent_id: int, **kwargs) -> Any:
        """Dispatch one task to the selected worker."""

    async def exec(
        self, input_data: Any = _NO_TASKS, **kwargs: Any
    ) -> list[dict]:
        """Return one outcome per task in input order."""
        if input_data is _NO_TASKS:
            return []
        tasks = input_data if isinstance(input_data, list) else [input_data]
        async with self._batch_lock:
            results = [{} for _ in tasks]
            queue = self._task_queue
            stop = object()

            async def consume(agent_id):
                while True:
                    item = await queue.get()
                    try:
                        if item is stop:
                            return
                        index, task = item
                        results[index] = await self._process_task(
                            agent_id, task, **kwargs
                        )
                    finally:
                        queue.task_done()

            async def produce():
                for item in enumerate(tasks):
                    await queue.put(item)
                for _ in workers:
                    await queue.put(stop)

            workers = [
                asyncio.create_task(consume(i))
                for i in range(min(len(tasks), len(self._agents)))
            ]
            running = [*workers, asyncio.create_task(produce())]
            try:
                await asyncio.gather(*running)
            finally:
                for worker in running:
                    worker.cancel()
                await asyncio.gather(*running, return_exceptions=True)
                while not queue.empty():
                    queue.get_nowait()
                    queue.task_done()
            return results
