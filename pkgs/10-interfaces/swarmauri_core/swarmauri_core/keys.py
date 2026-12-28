"""Backward-compatible exports for key provider interfaces and types."""

from __future__ import annotations

from .key_providers import IKeyProvider, ICryptoKeyRef, IKeySpec

__all__ = ["IKeyProvider", "ICryptoKeyRef", "IKeySpec"]
