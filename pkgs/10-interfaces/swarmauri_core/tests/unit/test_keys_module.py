from __future__ import annotations

from swarmauri_core import keys
from swarmauri_core.key_providers import IKeyProvider, ICryptoKeyRef, IKeySpec


def test_keys_module_exports_match_key_providers() -> None:
    assert keys.IKeyProvider is IKeyProvider
    assert keys.IKeySpec is IKeySpec
    assert keys.ICryptoKeyRef is ICryptoKeyRef
