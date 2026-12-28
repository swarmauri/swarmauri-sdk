"""Mixin implementing balance and transfer operations."""

from __future__ import annotations

from abc import abstractmethod
from collections.abc import Mapping
from typing import Any, ClassVar, Type, cast

from pydantic import BaseModel, ConfigDict
from swarmauri_core.billing import (
    IBalanceRef,
    IBalanceTransfers,
    ITransferRequest,
)

from .utils import extract_raw_payload, require_idempotency


class BalanceTransfersMixin(IBalanceTransfers, BaseModel):
    """Provides helpers for balance retrieval and transfers."""

    balance_ref_factory: ClassVar[Type[IBalanceRef]]

    model_config = ConfigDict(arbitrary_types_allowed=True, extra="allow")

    def get_balance(self) -> IBalanceRef:
        result = self._get_balance()
        if isinstance(result, IBalanceRef):
            return result
        raw = cast(Mapping[str, Any], result)
        payload = extract_raw_payload(raw)
        return self.balance_ref_factory(
            snapshot_id=str(raw.get("snapshot_id", "")),
            provider=str(raw.get("provider", "")),
            raw=payload,
        )

    def create_transfer(
        self, req: ITransferRequest, *, idempotency_key: str
    ) -> Mapping[str, Any]:
        require_idempotency(idempotency_key)
        result = self._create_transfer(req, idempotency_key=idempotency_key)
        return cast(Mapping[str, Any], result)

    @abstractmethod
    def _get_balance(self) -> IBalanceRef | Mapping[str, Any]:
        """Return the provider-specific balance payload."""

    @abstractmethod
    def _create_transfer(
        self, req: ITransferRequest, *, idempotency_key: str
    ) -> Mapping[str, Any]:
        """Create a transfer using the underlying provider API."""


__all__ = ["BalanceTransfersMixin"]
