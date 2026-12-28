"""Check ownership, registration and domain-only reconstruction."""

import inspect
from importlib.metadata import distribution
import pytest
from swarmauri_core import crypto as contracts
from swarmauri_base import crypto as bases
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.crypto.enums import KeyState, KeyUse, KeyType, ExportPolicy
from swarmauri_base.crypto import (
    KeySummary,
    KeyVersionInfo,
    KeyDescriptor,
    KeySummaryPage,
    CryptoKeyRef,
    AEADCiphertext,
    WrappedKey,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "KeySummary",
            "swarmauri.key_summaries",
            KeySummary(
                "demo",
                None,
                KeyType.OPAQUE,
                KeyState.ENABLED,
                1,
                (KeyUse.SIGN,),
                {},
            ),
        ),
        (
            "KeyVersionInfo",
            "swarmauri.key_version_info",
            KeyVersionInfo(1, 10.0, KeyState.ENABLED),
        ),
        (
            "KeyDescriptor",
            "swarmauri.key_descriptors",
            KeyDescriptor(
                "demo",
                None,
                KeyType.OPAQUE,
                KeyState.ENABLED,
                1,
                (KeyUse.SIGN,),
                ExportPolicy.NONE,
                {},
                (KeyVersionInfo(1, 10.0, KeyState.ENABLED),),
            ),
        ),
        (
            "KeySummaryPage",
            "swarmauri.key_summary_pages",
            KeySummaryPage(
                (
                    KeySummary(
                        "demo",
                        None,
                        KeyType.OPAQUE,
                        KeyState.ENABLED,
                        1,
                        (KeyUse.SIGN,),
                        {},
                    ),
                )
            ),
        ),
        (
            "CryptoKeyRef",
            "swarmauri.crypto_key_refs",
            CryptoKeyRef(
                "demo", 1, KeyType.OPAQUE, (KeyUse.SIGN,), ExportPolicy.NONE
            ),
        ),
        (
            "AEADCiphertext",
            "swarmauri.aead_ciphertexts",
            AEADCiphertext("demo", 1, "example", b"nonce", b"data", b"tag"),
        ),
        (
            "WrappedKey",
            "swarmauri.wrapped_keys",
            WrappedKey("demo", 1, "example", b"wrapped"),
        ),
    ],
)
def test_record(name, group, item):
    contract = getattr(contracts, "I" + name)
    base = getattr(bases, name + "Base")
    leaf = type(item)
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution("swarmauri_base").entry_points.select(
        group=group, name=name
    )
    assert entry.load() is leaf
    registration = ComponentBase._registry[base.__name__]
    assert registration["model_cls"] is base
    assert registration["subtypes"][name] is leaf
    assert item.resource == item.type == name
    payload = item.to_payload()
    assert set(payload) == {
        ("type" if key == "key_type" else key)
        for key in contract.__annotations__
    }
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"


def test_key_type_wire_compatibility():
    from hashlib import sha256

    ref = CryptoKeyRef(
        kid="demo",
        version=1,
        type=KeyType.ED25519,
        uses=(KeyUse.SIGN,),
        export_policy=ExportPolicy.NONE,
        material=b"private-example",
        public=b"public",
    )
    assert ref.type == "CryptoKeyRef"
    assert ref.key_type == ref.to_payload()["type"] == KeyType.ED25519
    assert ref.fingerprint == sha256(b"public").hexdigest()
    assert "private-example" not in repr(ref)
    assert ref.revised(material=None).material is None
    assert ref.material is not None
    with pytest.raises(TypeError):
        CryptoKeyRef(**ref.to_payload(), key_type=KeyType.OPAQUE)


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_value_examples(file):
    from pathlib import Path
    from runpy import run_path

    run_path(str(Path(__file__).parents[2] / "docs/values/crypto" / file))
