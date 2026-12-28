"""Check unique factory discovery for the domain contracts."""

from importlib.metadata import distribution
from swarmauri_base._record_factory import record_factory


def test_default_factories():
    package = distribution("swarmauri_signing_default")
    assert package.version == "0.1.0"
    expected = {
        "swarmauri.signatures": ["Signature"],
        "swarmauri.sign_intents": ["SignIntent"],
        "swarmauri.verify_intents": ["VerifyIntent"],
    }
    for group, names in expected.items():
        for name in names:
            (entry,) = package.entry_points.select(group=group, name=name)
            cls = entry.load()
            (base,) = cls.__bases__
            assert record_factory(base, group) is cls
