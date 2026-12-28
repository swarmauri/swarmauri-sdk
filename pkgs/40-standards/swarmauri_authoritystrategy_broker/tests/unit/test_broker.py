from dataclasses import asdict
import json
from unittest.mock import Mock
from types import SimpleNamespace as Record
import pytest
from swarmauri_core.delegation import IDelegationService
from swarmauri_core.tokens import ITokenService
from swarmauri_core.transports.i_http_client import IHttpClient
from swarmauri_core.invocations import (
    InvocationRequest,
    InvocationContext,
    EdgeAuthorizationBinding,
)
from swarmauri_core.permissions import Permission
from swarmauri_authoritystrategy_broker import (
    DelegationBroker,
    BrokerAuthorityStrategy,
    BrokerVerifier,
)


def setup():
    permission = Permission("read", "brief", "studio")
    edge = EdgeAuthorizationBinding(
        "edge", "editor", "docs", "read", (permission,)
    )
    service = Mock(spec=IDelegationService)
    service.validate.return_value = Record(task_id="task", grant_id="parent")
    service.delegate.return_value = Record(grant_id="child")
    service.credential.return_value = Record(token="signed")
    broker = DelegationBroker(
        {"edge": edge},
        {"docs": "reader"},
        service,
        Mock(spec=ITokenService),
        "issuer",
    )
    req = InvocationRequest(
        "id", "edge", "task", "read", permission, {"resource": "brief"}
    )
    return broker, req


@pytest.mark.unit
async def test_broker_derives_identity_from_transport():
    broker, req = setup()
    body = json.dumps(
        {"parent": "parent", "request": asdict(req), "peer": "editor"}
    )
    assert (await broker.handle("stranger", "/issue", body))[0] == 403
    broker.delegations.delegate.assert_not_called()
    assert await broker.handle("editor", "/issue", body) == (
        200,
        {"audience": "reader", "token": "signed"},
    )
    broker.delegations.delegate.assert_called_once_with(
        "parent", "editor", "reader", (req.permission,)
    )
    broker.delegations.verify.return_value = Record(
        holder="other", grant_id="child"
    )
    with pytest.raises(PermissionError):
        await broker.verify("reader", "signed", asdict(req.permission))


@pytest.mark.unit
async def test_remote_strategy_and_verifier():
    _, req = setup()
    client = Mock(spec=IHttpClient)
    response = Mock(status_code=200)
    client.arequest.return_value = response
    response.json.return_value = {"audience": "reader", "token": "signed"}
    strategy = BrokerAuthorityStrategy(client=client)
    ctx = InvocationContext("editor", "task", "parent")
    assert await strategy.credential(req, ctx, "reader") == "signed"
    with pytest.raises(PermissionError):
        await strategy.credential(req, ctx, "other")
    response.status_code = 403
    with pytest.raises(PermissionError):
        await BrokerVerifier(client).verify("signed", "reader", req.permission)
