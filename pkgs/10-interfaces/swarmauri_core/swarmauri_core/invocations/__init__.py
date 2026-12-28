"""Shared invocations contracts."""

from .IInvocationContext import IInvocationContext
from .IEdgeAuthorizationBinding import IEdgeAuthorizationBinding
from .IInvocationRequest import IInvocationRequest
from .IInvocationResult import IInvocationResult
from .IInvoker import IInvoker
from .IAuthorityStrategy import IAuthorityStrategy

__all__ = [
    "IInvoker",
    "IAuthorityStrategy",
    "IInvocationContext",
    "IEdgeAuthorizationBinding",
    "IInvocationRequest",
    "IInvocationResult",
]
