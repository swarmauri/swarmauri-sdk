"""Run the task invocation example locally."""

import asyncio
from pathlib import Path
from tempfile import TemporaryDirectory
from time import time

from swarmauri_base.executions import ExecutionDriverBase
from swarmauri_executionrecords_default import (
    DriverStep,
    ExecutionCapabilities,
)
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
from swarmauri_taskrecord_default import TaskRecord
from swarmauri_execution_default import DefaultExecutionController
from swarmauri_invoker_task import TaskInvoker
from swarmauri_runstore_sqlite import SqliteRunStore
from swarmauri_taskstore_sqlite import SqliteTaskStore


async def main():
    permission = Permission("documents:read", "brief", "studio")
    edge = EdgeAuthorizationBinding(
        "read-brief",
        "editor",
        "documents",
        "read",
        (permission,),
        delegated=False,
    )
    context = InvocationContext("editor", "review")
    request = InvocationRequest(
        "call-1",
        edge.edge_id,
        context.task_id,
        "read",
        permission,
        {"resource": "brief"},
    )

    class Reader(ExecutionDriverBase):
        def supports(self):
            return ExecutionCapabilities()

        async def step(self, snapshot):
            resource = snapshot.state["arguments"]["resource"]
            return DriverStep(
                {}, completed=True, result={"brief": "Winter issue"}[resource]
            )

    with TemporaryDirectory() as directory:
        tasks = SqliteTaskStore(path=Path(directory) / "tasks.db")
        tasks.create(
            TaskRecord(
                "review", "editor", "studio", (permission,), int(time()) + 60
            )
        )
        controller = DefaultExecutionController(
            tasks=tasks,
            checkpoints=SqliteRunStore(path=Path(directory) / "runs.db"),
            drivers={"reader": Reader()},
        )
        invoker = TaskInvoker(
            edge=edge, controller=controller, driver="reader"
        )
        result = await invoker.invoke(request, context)
        snapshot = result.value
        final = await controller.advance(snapshot.execution_id)
        print(snapshot.status, final.status, final.result)
        print(controller.get(snapshot.execution_id).status)


if __name__ == "__main__":
    asyncio.run(main())
