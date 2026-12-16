import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory

from swarmauri_agent_execution import ExecutionAgent, WorkBinding
from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_core.executions import DriverStep, ExecutionCapabilities
from swarmauri_core.permissions import Permission
from swarmauri_decisionprovider_rule import RuleDecisionProvider
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_taskmanager_default import DefaultTaskManager
from swarmauri_taskstore_sqlite import SqliteTaskStore


class ReleaseDriver(ExecutionDriverBase):
    """Build a preview and record a local publication decision. No network calls."""

    def supports(self):
        return ExecutionCapabilities()

    async def step(self, snapshot):
        state = snapshot.state
        if "preview" not in state:
            channel = state["answers"][0][1] if state["answers"] else "preview"
            return DriverStep(
                {**state, "preview": f"{channel} / {state['prompt']}"}
            )
        return DriverStep(state, completed=True, result=state["preview"])


async def main():
    with TemporaryDirectory() as folder:
        drivers = {"release": ReleaseDriver()}
        bindings = (
            WorkBinding(
                "preview",
                "release",
                Permission("prepare", "release", "studio"),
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
        agent = ExecutionAgent(
            manager=manager,
            controller=controller,
            store=store,
            subject="operator",
            tenant="studio",
            bindings=bindings,
            provider=RuleDecisionProvider(),
        )
        progress = await agent.aexec("Winter update")
        print(progress.results)
        print(progress.status)


if __name__ == "__main__":
    asyncio.run(main())
