"""Interchangeable standing-workload and delegated authority strategies."""

from typing import ClassVar, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import AuthorityStrategyBase
from swarmauri_core.delegation import IDelegationService


@ComponentBase.register_type(
    AuthorityStrategyBase, "DelegatedAuthorityStrategy"
)
class DelegatedAuthorityStrategy(AuthorityStrategyBase):
    """Narrow a task grant for the configured receiving workload."""

    authority_kind: ClassVar[str] = "delegated"
    type: Literal["DelegatedAuthorityStrategy"] = "DelegatedAuthorityStrategy"
    delegations: IDelegationService = Field(exclude=True, repr=False)
    recipient: str

    async def credential(self, request, context, audience):
        if context.task_id != request.task_id or not context.grant_id:
            raise PermissionError("A matching task grant is required")
        parent = self.delegations.validate(
            context.grant_id, context.actor, request.permission
        )
        if parent.task_id != request.task_id:
            raise PermissionError("Grant belongs to another task")
        child = self.delegations.delegate(
            parent.grant_id,
            context.actor,
            self.recipient,
            (request.permission,),
        )
        credential = await self.delegations.credential(
            child.grant_id, context.actor, audience, request.permission
        )
        return credential.token
