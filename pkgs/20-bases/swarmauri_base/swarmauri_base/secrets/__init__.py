"""Resolve secret references without loading a plugin host."""

from __future__ import annotations

import os
from collections.abc import Callable, Mapping


def resolve_secret_ref(
    secret_ref: str,
    *,
    providers: Mapping[str, Callable[[str], str]] | None = None,
) -> str:
    """Resolve env:NAME or :NAME, or pass a named provider's get method."""
    provider, separator, name = secret_ref.partition(":")
    if not separator or not name:
        raise ValueError("Expected a provider:name secret reference")
    if provider in ("", "env"):
        value = os.getenv(name)
        if value is None:
            raise KeyError(f"Environment variable {name} not set")
        return value
    if providers is None or provider not in providers:
        raise RuntimeError(f"No secret provider configured for {provider!r}")
    return providers[provider](name)


__all__ = ["resolve_secret_ref"]
