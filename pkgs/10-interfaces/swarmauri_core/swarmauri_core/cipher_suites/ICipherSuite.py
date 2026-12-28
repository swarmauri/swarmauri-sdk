from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Iterable, Mapping, Sequence

from .types import (
    Alg,
    CipherOp,
    Features,
    KeyRef,
    NormalizedDescriptor,
    ParamMapping,
)


class ICipherSuite(ABC):
    """Resolution and policy contract for cipher suite descriptors."""

    @abstractmethod
    def suite_id(self) -> str:
        """Return the stable identifier for the suite."""

    @abstractmethod
    def supports(self) -> Mapping[CipherOp, Iterable[Alg]]:
        """Return the allow-list of algorithms grouped by operation."""

    @abstractmethod
    def default_alg(
        self, op: CipherOp, *, for_key: KeyRef | None = None
    ) -> Alg:
        """Return the default algorithm for ``op`` under the current policy."""

    @abstractmethod
    def normalize(
        self,
        *,
        op: CipherOp,
        alg: Alg | None = None,
        key: KeyRef | None = None,
        params: ParamMapping | None = None,
        dialect: str | None = None,
    ) -> NormalizedDescriptor:
        """Return a normalized descriptor for the requested operation."""

    @abstractmethod
    def policy(self) -> Mapping[str, Any]:
        """Return the effective policy toggles for the suite."""

    @abstractmethod
    def features(self) -> Features:
        """Return descriptive metadata describing the suite capabilities."""

    @abstractmethod
    def lint(self) -> Sequence[str]:
        """
        Return linter warnings about misconfiguration or policy conflicts.
        """
        pass
