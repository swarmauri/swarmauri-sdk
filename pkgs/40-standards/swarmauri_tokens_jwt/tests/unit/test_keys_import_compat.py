from __future__ import annotations

import importlib

from swarmauri_core.key_providers import IKeyProvider
from swarmauri_base.key_providers.enums import KeyAlg
from swarmauri_base.key_providers.KeySpecBase import KeySpecBase


def test_legacy_keys_module_imports() -> None:
    keys_module = importlib.import_module("swarmauri_core.keys")

    assert keys_module.IKeyProvider is IKeyProvider
    assert not hasattr(keys_module, "KeyAlg")
    assert KeySpecBase.model_fields["alg"].annotation is KeyAlg
