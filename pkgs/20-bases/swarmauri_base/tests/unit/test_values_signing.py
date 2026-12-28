"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution
import pytest
from swarmauri_core import signing as contracts
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.signing import (
    Signature,
    SignIntent,
    VerifyIntent,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "Signature",
            "swarmauri.signatures",
            Signature("demo", 1, "jws", "detached", "example", b"artifact"),
        ),
        (
            "SignIntent",
            "swarmauri.sign_intents",
            SignIntent("jws", "detached", "example"),
        ),
        (
            "VerifyIntent",
            "swarmauri.verify_intents",
            VerifyIntent("jws", "detached"),
        ),
    ],
)
def test_record(name, group, item):
    assert not distribution("swarmauri-base").entry_points.select(group=group)
    contract = getattr(contracts, "I" + name)
    leaf = type(item)
    assert leaf.__name__ == name
    assert isinstance(item, contract)
    assert not issubclass(leaf, ComponentBase)
    payload = item.to_payload()
    assert set(payload) == {
        ("type" if key == "key_type" else key)
        for key in contract.__annotations__
    }
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"


def test_signature_mapping():
    from collections.abc import Mapping

    record = Signature(
        None,
        None,
        "cms",
        "detached",
        "example",
        b"artifact",
        cert_chain_der=[b"first", b"second"],
    )
    assert isinstance(record, Mapping)
    assert len(record) == 13
    assert dict(record) == record.to_payload()
    assert record["sig"] == record.artifact
    assert record.chain == (b"first", b"second")
    assert (
        Signature(None, None, "cms", "attached", "example", b"data").sig
        is None
    )
    with pytest.raises(KeyError):
        record["resource"]


@pytest.mark.parametrize("file", ["usage.py", "quick_start.py"])
def test_value_examples(file):
    from pathlib import Path
    from runpy import run_path

    run_path(str(Path(__file__).parents[2] / "docs/values/signing" / file))
