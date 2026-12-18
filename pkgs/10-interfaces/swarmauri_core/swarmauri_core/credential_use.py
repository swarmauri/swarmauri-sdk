"""Provider-neutral operation messages. No credential material or grant tokens."""

import re
from dataclasses import dataclass
from enum import StrEnum
from urllib.parse import urlsplit


@dataclass(frozen=True, slots=True)
class CredentialRef:
    id: str
    revision: int

    def __post_init__(self):
        if (
            type(self.revision) is not int
            or self.revision < 1
            or not re.fullmatch("[A-Za-z0-9_.:-]{1,256}", self.id)
        ):
            raise ValueError("invalid reference")


@dataclass(frozen=True, slots=True)
class CredentialTarget:
    tenant: str
    origin: str

    def __post_init__(self):
        u = urlsplit(self.origin)
        if (
            not self.tenant
            or u.scheme not in {"https", "ssh", "db"}
            or not u.hostname
            or not re.fullmatch("[a-z0-9.-]+", u.hostname)
            or self.origin
            != f"{u.scheme}://{u.hostname}" + (f":{u.port}" if u.port else "")
        ):
            raise ValueError("exact origin required")


@dataclass(frozen=True, slots=True)
class CredentialRequest:
    caller: str
    target: CredentialTarget
    action: str
    correlation_id: str
    reference: CredentialRef | None = None
    scopes: tuple[str, ...] = ()

    def __post_init__(self):
        if (
            not isinstance(self.target, CredentialTarget)
            or not isinstance(self.scopes, tuple)
            or (
                self.reference is not None
                and not isinstance(self.reference, CredentialRef)
            )
        ):
            raise ValueError("invalid request")
        for value in (
            self.caller,
            self.action,
            self.correlation_id,
            self.target.tenant,
            *self.scopes,
        ):
            if not re.fullmatch("[A-Za-z0-9_.:@-]{1,256}", value):
                raise ValueError("invalid field")


class Outcome(StrEnum):
    COMPLETED = "completed"
    DENIED = "denied"
    UNSUPPORTED = "unsupported"
    EXPIRED = "expired"
    APPROVAL_REQUIRED = "approval_required"
    SELECTION_REQUIRED = "selection_required"


@dataclass(frozen=True, slots=True)
class CredentialUseResult:
    outcome: Outcome

    def __post_init__(self):
        if not isinstance(self.outcome, Outcome):
            raise TypeError("invalid outcome")


@dataclass(frozen=True, slots=True)
class VaultStatus:
    locked: bool
    actions: tuple[str, ...] = ()


CredentialUseRequest = CredentialRequest
AuthenticationRequest = CredentialRequest
AuthenticationResult = CredentialUseResult
