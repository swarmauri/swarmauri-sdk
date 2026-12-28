"""Optional lifecycle for issuers accepting externally signed requests."""

from abc import ABC, abstractmethod
from typing import Protocol


class ICertificateOrder(Protocol):
    """Read-only order returned by an enrollment provider."""

    @property
    def order_id(self) -> str: ...

    @property
    def status(self) -> str: ...

    @property
    def chain(self) -> tuple[bytes, ...]: ...

    @property
    def retry_after(self) -> int | None: ...


class ICertificateEnrollment(ABC):
    """Only invoke operations advertised by supports()['features']."""

    @abstractmethod
    async def submit_csr(self, csr: bytes) -> ICertificateOrder:
        pass

    @abstractmethod
    async def get_order(self, order_id: str) -> ICertificateOrder:
        pass

    @abstractmethod
    async def retrieve_certificate(self, order_id: str) -> tuple[bytes, ...]:
        pass

    @abstractmethod
    async def renew_certificate(self, csr: bytes) -> ICertificateOrder:
        pass

    @abstractmethod
    async def revoke_certificate(self, order_id: str, *, reason: str) -> None:
        pass
