"""Operation messages exclude credential material and grant tokens."""

from abc import ABC, abstractmethod
from typing import Literal


class ICredentialRef(ABC):
    id: str
    revision: int

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class ICredentialTarget(ABC):
    tenant: str
    origin: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class ICredentialRequest(ABC):
    caller: str
    target: ICredentialTarget
    action: str
    correlation_id: str
    reference: ICredentialRef | None
    scopes: tuple[str, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


IOutcome = Literal[
    "completed",
    "denied",
    "unsupported",
    "expired",
    "approval_required",
    "selection_required",
]


class ICredentialUseResult(ABC):
    outcome: IOutcome

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IVaultStatus(ABC):
    locked: bool
    actions: tuple[str, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...
