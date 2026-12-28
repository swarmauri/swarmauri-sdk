"""Intent specifications for signing and verification operations."""

from __future__ import annotations


try:  # pragma: no cover - typing upgrade path
    from typing import Literal
except ImportError:  # pragma: no cover - Python <3.8 fallback (not expected)
    Literal = str  # type: ignore[misc,assignment]


Mode = Literal["detached", "attached"]
Format = Literal["jws", "cms", "openpgp", "pades"]


__all__ = ["Mode", "Format"]
