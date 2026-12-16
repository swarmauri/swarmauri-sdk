"""Exercise task dispatch through the public invocation contract."""

from dataclasses import replace
from unittest.mock import create_autospec

import pytest
from swarmauri_core.executions import IExecutionController
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_task import TaskInvoker

permission = Permission("read", "brief", "studio")
edge = EdgeAuthorizationBinding(
    "edge", "editor", "documents", "read", (permission,), delegated=False
)
context = InvocationContext("editor", "task", "grant", "parent")
request = InvocationRequest(
    "id", "edge", "task", "read", permission, {"resource": "brief"}
)


@pytest.mark.unit
async def test_parent_and_driver_are_host_owned():
    controller = create_autospec(IExecutionController, instance=True)
    invoker = TaskInvoker(edge=edge, controller=controller, driver="reader")
    result = await invoker.invoke(
        replace(request, parent_execution_id="spoof"), context
    )
    controller.start.assert_called_once_with(
        task_id="task",
        driver="reader",
        parent_id="parent",
        state={
            "invocation_id": "id",
            "operation": "read",
            "arguments": {"resource": "brief"},
        },
    )
    assert result.value is controller.start.return_value
    controller.advance.assert_not_called()


@pytest.mark.unit
async def test_inactive_task_error_propagates():
    controller = create_autospec(IExecutionController, instance=True)
    controller.start.side_effect = PermissionError("inactive")
    with pytest.raises(PermissionError, match="inactive"):
        await TaskInvoker(
            edge=edge, controller=controller, driver="reader"
        ).invoke(request, context)
