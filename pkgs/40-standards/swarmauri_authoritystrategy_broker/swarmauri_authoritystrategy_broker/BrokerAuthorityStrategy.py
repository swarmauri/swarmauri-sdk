"""Remote issuance and online verification over authenticated HTTP."""

from dataclasses import asdict
import json
from dataclasses import dataclass
from types import SimpleNamespace
from typing import ClassVar, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import AuthorityStrategyBase
from swarmauri_core.transports.i_http_client import IHttpClient
from swarmauri_invocationendpoint_default.codec import decode_request
from swarmauri_core.invocations import InvocationContext
from swarmauri_core.permissions import Permission
from swarmauri_authoritystrategy_delegated import DelegatedAuthorityStrategy


async def _post(client, path, data):
    response = await client.arequest("POST", path, json=data)
    if response.status_code == 403:
        raise PermissionError(
            response.json().get("error", "Broker denied request")
        )
    response.raise_for_status()
    return response.json()


@ComponentBase.register_type(AuthorityStrategyBase, "BrokerAuthorityStrategy")
class BrokerAuthorityStrategy(AuthorityStrategyBase):
    """Request one child credential from an authenticated broker."""

    type: Literal["BrokerAuthorityStrategy"] = "BrokerAuthorityStrategy"
    authority_kind: ClassVar[str] = "delegated"
    client: IHttpClient = Field(exclude=True, repr=False)

    async def credential(self, request, context, audience):
        if not context.grant_id or context.task_id != request.task_id:
            raise PermissionError("A matching task grant is required")
        data = await _post(
            self.client,
            "/issue",
            {"parent": context.grant_id, "request": asdict(request)},
        )
        if data["audience"] != audience:
            raise PermissionError("Broker audience mismatch")
        return data["token"]


@dataclass(frozen=True)
class BrokerVerifier:
    """Use online checks at the recipient, including on duplicate delivery."""

    client: IHttpClient

    async def verify(
        self, token, audience, permission=None, *, issuer=None, leeway_s=0
    ):
        result = await _post(
            self.client,
            "/verify",
            {
                "token": token,
                "permission": asdict(permission)
                if permission is not None
                else None,
            },
        )
        if result["audience"] != audience or (
            issuer and result["issuer"] != issuer
        ):
            raise PermissionError("Broker identity mismatch")
        data = result["verified"]
        if permission is None:
            return data
        return SimpleNamespace(
            holder=data["holder"], grant_id=data["grant_id"]
        )


@dataclass
class DelegationBroker:
    """Bind configured edges to certificate identities supplied by the host.

    Each recipient is also its token audience. Route handlers must derive
    peer from the verified connection, never from the JSON payload.
    """

    edges: dict
    recipients: dict
    delegations: object
    tokens: object
    issuer: str

    async def issue(self, peer, parent, request):
        edge = self.edges.get(request.edge_id)
        if (
            not parent
            or not edge
            or not edge.delegated
            or edge.edge_id != request.edge_id
            or peer != edge.caller
            or request.operation != edge.operation
            or request.arguments.get("resource") != request.permission.resource
            or request.permission not in edge.permissions
        ):
            raise PermissionError("Wrong caller or request")
        recipient = self.recipients[edge.service]
        context = InvocationContext(peer, request.task_id, parent)
        strategy = DelegatedAuthorityStrategy(
            delegations=self.delegations, recipient=recipient
        )
        token = await strategy.credential(request, context, recipient)
        return {"token": token, "audience": recipient}

    async def verify(self, peer, token, permission):
        if peer not in self.recipients.values():
            raise PermissionError("Unknown recipient")
        if permission is None:
            data = await self.tokens.verify(
                token, issuer=self.issuer, audience=peer, leeway_s=0
            )
        else:
            grant = await self.delegations.verify(
                token, peer, Permission(**permission)
            )
            data = {"holder": grant.holder, "grant_id": grant.grant_id}
        if data.get("holder") != peer:
            raise PermissionError("Wrong grant holder")
        return {"audience": peer, "issuer": self.issuer, "verified": data}

    async def handle(self, peer, path, body):
        """Handle an authenticated POST. Return a status and JSON object."""
        if path not in ("/verify", "/issue"):
            return 404, {}
        try:
            data = json.loads(body)
            if path == "/issue":
                request = decode_request(json.dumps(data["request"]))
                return 200, await self.issue(peer, data["parent"], request)
            return 200, await self.verify(
                peer, data["token"], data["permission"]
            )
        except PermissionError:
            return 403, {"error": "Broker denied request"}
        except (ValueError, TypeError, KeyError):
            return 400, {"error": "Invalid broker request"}
