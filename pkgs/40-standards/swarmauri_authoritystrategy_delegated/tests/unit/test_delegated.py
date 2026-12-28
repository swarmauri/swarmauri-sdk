from types import SimpleNamespace as Record
from unittest.mock import Mock
import pytest
from swarmauri_authoritystrategy_delegated import DelegatedAuthorityStrategy
from swarmauri_core.delegation import IDelegationService


@pytest.mark.unit
async def test_chain_and_task_binding():
    svc = Mock(spec=IDelegationService)
    strategy = DelegatedAuthorityStrategy(delegations=svc, recipient="worker")
    ctx = Record(task_id="task", actor="editor", grant_id="parent")
    req = Record(task_id="task", permission="read")
    svc.validate.return_value = Record(task_id="other")
    with pytest.raises(PermissionError):
        await strategy.credential(req, ctx, "docs")
    svc.delegate.assert_not_called()
    svc.validate.return_value = Record(task_id="task", grant_id="parent")
    svc.delegate.return_value = Record(grant_id="child")
    svc.credential.return_value = Record(token="jwt")
    assert await strategy.credential(req, ctx, "docs") == "jwt"
    svc.delegate.assert_called_once_with(
        "parent", "editor", "worker", ("read",)
    )
    svc.credential.assert_awaited_once_with("child", "editor", "docs", "read")
