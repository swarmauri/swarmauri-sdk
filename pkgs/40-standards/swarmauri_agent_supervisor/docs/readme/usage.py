import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_agent_execution import WorkBinding
from swarmauri_agent_supervisor import AgentWorkerDriver, SupervisorAgent
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_permission_default import Permission
from swarmauri_decisionprovider_rule import RuleDecisionProvider
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_taskmanager_default import DefaultTaskManager
from swarmauri_taskstore_sqlite import SqliteTaskStore


class InventoryAgent(AgentBase):
    """Return stock from the local warehouse."""

    llm: None = None
    units: int = 8

    async def aexec(self, input_str, llm_kwargs=None):
        print("Inventory worker", input_str.binding, input_str.task_id)
        return {"available": self.units}


class FulfillmentAgent(AgentBase):
    """Prepare a local packing list from the approved upstream stock check."""

    llm: None = None

    async def aexec(self, input_str, llm_kwargs=None):
        stock = input_str.inputs["inventory"]["available"]
        if stock < 3:
            raise ValueError("Not enough inventory")
        print("Packing worker", input_str.binding, input_str.task_id)
        return {"packed": 3, "remaining": stock - 3}


async def main():
    with TemporaryDirectory() as folder:
        drivers = {
            "warehouse": AgentWorkerDriver(worker=InventoryAgent()),
            "packing": AgentWorkerDriver(worker=FulfillmentAgent()),
        }
        bindings = (
            WorkBinding(
                "inventory", "warehouse", Permission("read", "stock", "studio")
            ),
            WorkBinding(
                "fulfill",
                "packing",
                Permission("pack", "order-42", "studio"),
                after=("inventory",),
                approval=False,
            ),
        )
        store = SqliteTaskStore(path=Path(folder) / "tasks.db")
        controller = DefaultExecutionController(
            tasks=store,
            checkpoints=SqliteRunStore(path=Path(folder) / "runs.db"),
            drivers=drivers,
        )
        manager = DefaultTaskManager(store=store, executions=controller)
        agent = SupervisorAgent(
            workers=drivers,
            manager=manager,
            controller=controller,
            store=store,
            subject="operator",
            tenant="studio",
            bindings=bindings,
            provider=RuleDecisionProvider(),
        )
        progress = await agent.aexec("Pack three units for order 42")
        for decision in progress.history:
            print(decision.action, decision.target)
        print(progress.status)


if __name__ == "__main__":
    asyncio.run(main())
