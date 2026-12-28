from abc import abstractmethod
import argparse
import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_agent_execution import WorkBinding
from swarmauri_agent_supervisor import AgentWorkerDriver, SupervisorAgent
from swarmauri_base.agents.AgentBase import AgentBase
from swarmauri_base.decisions import Decision
from swarmauri_base.permissions import Permission
from swarmauri_decisionprovider_rule import RuleDecisionProvider
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_skill_human_interaction import HumanInteractionSkill
from swarmauri_taskmanager_default import DefaultTaskManager
from swarmauri_taskstore_sqlite import SqliteTaskStore


class _AsyncWorker(AgentBase):
    """Run the demo's async workers from synchronous agent consumers."""

    @abstractmethod
    async def aexec(self, input_str="", llm_kwargs=None): ...

    def exec(self, input_data="", llm_kwargs=None):
        return asyncio.run(self.aexec(input_data, llm_kwargs))


class InventoryAgent(_AsyncWorker):
    """Return stock from the local warehouse."""

    llm: None = None
    units: int = 8

    async def aexec(self, input_str, llm_kwargs=None):
        print("Inventory worker", input_str.binding, input_str.task_id)
        return {"available": self.units}


class FulfillmentAgent(_AsyncWorker):
    """Prepare a local packing list from the approved upstream stock check."""

    llm: None = None

    async def aexec(self, input_str, llm_kwargs=None):
        stock = input_str.inputs["inventory"]["available"]
        if stock < 3:
            raise ValueError("Not enough inventory")
        print("Packing worker", input_str.binding, input_str.task_id)
        return {"packed": 3, "remaining": stock - 3}


class ReserveAgent(_AsyncWorker):
    """Hold the last three items for pickup rather than shipping them."""

    llm: None = None

    async def aexec(self, input_str, llm_kwargs=None):
        stock = input_str.inputs["inventory"]["available"]
        if stock != 3:
            raise ValueError("Expected the last three units")
        print("Reservation worker", input_str.task_id)
        return {"held": 3, "remaining": 0}


def policy(view):
    if dict(view.states)["inventory"] == "completed":
        import json

        stock = json.loads(dict(view.results)["inventory"])["available"]
        if stock < 3:
            return Decision("stop")
        if dict(view.states)["fulfill"] == "new":
            driver = "reserve" if stock == 3 else "packing"
            return Decision("start", "fulfill", driver=driver)
    return None


async def main(interactive=False, deny=False, stock=8):
    with TemporaryDirectory() as folder:
        drivers = {
            "warehouse": AgentWorkerDriver(worker=InventoryAgent(units=stock)),
            "packing": AgentWorkerDriver(worker=FulfillmentAgent()),
            "reserve": AgentWorkerDriver(worker=ReserveAgent()),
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
                approval=True,
                alternatives=("reserve",),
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
            skills=(HumanInteractionSkill.from_default(),),
            provider=RuleDecisionProvider(rules=(policy,)),
        )
        task_id = agent.submit("Fulfill order 42 for three units")
        print("Task", task_id)
        progress = await agent.run(task_id)
        while progress.pending:
            pending = progress.pending
            question = pending.decision
            print(question.action, question.question)
            if question.action == "clarify":
                answer = input("Channel > ") if interactive else "beta"
            else:
                answer = (
                    input("Approve? [yes/no] > ").strip().lower() == "yes"
                    if interactive
                    else not (deny and question.action == "approve")
                )
            agent.respond(task_id, pending.interaction_id, answer)

            progress = await agent.run(task_id)
        for choice in progress.history:
            print("Decision", choice.action, choice.target, choice.driver)
        print("Results", progress.results)
        print(progress.status)


def cli():
    parser = argparse.ArgumentParser()
    parser.add_argument("--interactive", action="store_true")
    parser.add_argument("--deny", action="store_true")
    parser.add_argument("--stock", type=int, default=8)
    asyncio.run(main(**vars(parser.parse_args())))
