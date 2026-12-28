from dataclasses import asdict
from types import SimpleNamespace as Record
from unittest.mock import Mock
import pytest
from swarmauri_authoritystrategy_workload import WorkloadAuthorityStrategy
from swarmauri_core.permissions import IPermissionPolicy
from swarmauri_core.tokens import ITokenService
from swarmauri_core.permissions import Permission


@pytest.mark.unit
async def test_only_standing_permissions():
    token = Mock(spec=ITokenService)
    policy = Mock(spec=IPermissionPolicy)
    p = Permission("read", "doc", "org")
    strategy = WorkloadAuthorityStrategy(
        tokens=token,
        policy=policy,
        issuer="issuer",
        kid="kid",
        permissions={"app": (p,)},
    )
    req = Record(task_id="task", permission=p)
    ctx = Record(actor="app", task_id="task")
    policy.authorize.return_value = Record(allowed=False)
    with pytest.raises(PermissionError):
        await strategy.credential(req, ctx, "docs")
    token.mint.assert_not_called()
    policy.authorize.return_value = Record(allowed=True)
    await strategy.credential(req, ctx, "docs")
    claims = token.mint.await_args.args[0]
    assert claims["sub"] == "app" and "grant_id" not in claims
    assert claims["permission"] == asdict(p)
