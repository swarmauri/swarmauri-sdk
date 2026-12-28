"""Interchangeable standing-workload and delegated authority strategies."""

from dataclasses import asdict
from typing import ClassVar, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.invocations import AuthorityStrategyBase
from swarmauri_core.permissions import IPermissionPolicy
from swarmauri_core.permissions import Permission
from swarmauri_core.tokens import ITokenService


@ComponentBase.register_type(
    AuthorityStrategyBase, "WorkloadAuthorityStrategy"
)
class WorkloadAuthorityStrategy(AuthorityStrategyBase):
    """Use standing service permissions without inheriting user authority."""

    authority_kind: ClassVar[str] = "workload"
    type: Literal["WorkloadAuthorityStrategy"] = "WorkloadAuthorityStrategy"
    tokens: ITokenService = Field(exclude=True, repr=False)
    policy: IPermissionPolicy = Field(exclude=True, repr=False)
    permissions: dict[str, tuple[Permission, ...]]
    issuer: str
    kid: str
    algorithm: str = "RS256"

    async def credential(self, request, context, audience):
        available = self.permissions.get(context.actor, ())
        if not self.policy.authorize(available, request.permission).allowed:
            raise PermissionError("Workload permission denied")
        return await self.tokens.mint(
            {
                "sub": context.actor,
                "task_id": context.task_id,
                "permission": asdict(request.permission),
            },
            alg=self.algorithm,
            kid=self.kid,
            issuer=self.issuer,
            audience=audience,
            lifetime_s=120,
        )
