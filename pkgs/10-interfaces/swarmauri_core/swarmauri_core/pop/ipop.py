from __future__ import annotations

from swarmauri_core.pop.vocabulary import IPoPKindValue
import enum
from abc import ABC, abstractmethod
from .IPoPVerifyPolicy import IPoPVerifyPolicy as IPoPVerifyPolicy

from typing import Iterable, Mapping, Protocol

from .types import IHttpParts
from .ICnfBinding import ICnfBinding


class ReplayHooks(Protocol):
    """Protocol for replay-detection storage hooks."""

    def seen(self, scope: str, key: str) -> bool: ...

    def mark(self, scope: str, key: str, ttl_s: int) -> None: ...


class KeyResolver(Protocol):
    """Protocol for resolving verification keys by kid or binding."""

    def by_kid(self, kid: bytes) -> object | None: ...

    def by_thumb(self, bind: ICnfBinding) -> object | None: ...


class IPoPVerifier(ABC):
    """Scheme-specific verifier for request-bound proof-of-possession
    artefacts."""

    @property
    @abstractmethod
    def kind(self) -> IPoPKindValue: ...

    @abstractmethod
    def features(self) -> enum.Flag: ...

    @abstractmethod
    def algs(self) -> Iterable[str]: ...

    @abstractmethod
    async def verify_http(
        self,
        req: IHttpParts,
        cnf: ICnfBinding,
        *,
        policy: IPoPVerifyPolicy | None = None,
        replay: ReplayHooks | None = None,
        keys: KeyResolver | None = None,
        extras: Mapping[str, object] | None = None,
    ) -> None: ...
