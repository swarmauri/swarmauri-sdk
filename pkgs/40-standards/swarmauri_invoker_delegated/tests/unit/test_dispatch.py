"""Exercise delegated dispatch through the public invocation contract."""

from unittest.mock import AsyncMock

import pytest
from swarmauri_invocationrecords_default import (
    EdgeAuthorizationBinding,
    InvocationContext,
    InvocationRequest,
)
from swarmauri_permission_default import Permission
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
    authority = AsyncMock()
    authority.authority_kind = strategy.authority_kind
    backend = DefaultInvoker.model_construct(
        edges={"edge": edge.revised(delegated=delegated)},
        authorities={"edge": authority},
    )
    with pytest.raises(PermissionError):
        await DelegatedInvoker(backend=backend).invoke(
            request, context.revised(grant_id=grant)
        )
    authority.credential.assert_not_awaited()
