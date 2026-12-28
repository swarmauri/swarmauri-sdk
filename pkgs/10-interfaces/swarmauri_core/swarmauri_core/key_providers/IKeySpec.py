"""Parameters for key creation or import."""

from swarmauri_core.key_providers.vocabulary import (
    IKeyAlgValue,
    IKeyClassValue,
)
from swarmauri_core.crypto.vocabulary import IExportPolicyValue, IKeyUseValue
from abc import ABC, abstractmethod
from typing import Self


class IKeySpec(ABC):
    """Parameters for key creation or import."""

    klass: IKeyClassValue
    alg: IKeyAlgValue
    uses: tuple[IKeyUseValue, ...]
    export_policy: IExportPolicyValue
    encoding: str | None
    private_format: str | None
    public_format: str | None
    encryption: str | None
    size_bits: int | None
    label: str | None
    tags: dict[str, object] | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]:
        """Return domain fields without component metadata."""

    @abstractmethod
    def revised(self, **changes: object) -> Self:
        """Return a validated copy with the supplied changes."""
