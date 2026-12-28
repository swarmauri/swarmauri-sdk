"""Shared permissions contracts."""

from .IPermission import IPermission
from .IAuthorizationDecision import IAuthorizationDecision
from .IPermissionPolicy import IPermissionPolicy

__all__ = ["IPermissionPolicy", "IPermission", "IAuthorizationDecision"]
