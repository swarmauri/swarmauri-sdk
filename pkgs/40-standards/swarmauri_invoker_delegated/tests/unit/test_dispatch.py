"""Exercise delegated dispatch through the public invocation contract."""

from dataclasses import replace
from unittest.mock import create_autospec

import pytest
from swarmauri_core.invocations import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_core.permissions import Permission
from swarmauri_invoker_default import (
    DefaultInvoker,
    DelegatedAuthorityStrategy,
    WorkloadAuthorityStrategy,
)
from swarmauri_invoker_delegated import DelegatedInvoker

permission = Permission("read", "brief", "studio")
edge = EdgeAuthorizationBinding(
    "edge", "editor", "documents", "read", (permission,), delegated=False
)
context = InvocationContext("editor", "task", "grant", "parent")
request = InvocationRequest(
    "id", "edge", "task", "read", permission, {"resource": "brief"}
)


@pytest.mark.unit
@pytest.mark.parametrize(
    "delegated,grant,strategy",
    [
        (False, "grant", DelegatedAuthorityStrategy),
        (True, None, DelegatedAuthorityStrategy),
        (True, "grant", WorkloadAuthorityStrategy),
    ],
)
async def test_no_fallback_to_workload_authority(delegated, grant, strategy):
    backend = create_autospec(DefaultInvoker, instance=True)
    backend.edges = {"edge": replace(edge, delegated=delegated)}
    backend.authorities = {"edge": create_autospec(strategy, instance=True)}
    with pytest.raises(PermissionError):
        await DelegatedInvoker(backend=backend).invoke(
            request, replace(context, grant_id=grant)
        )
    backend.invoke.assert_not_called()
