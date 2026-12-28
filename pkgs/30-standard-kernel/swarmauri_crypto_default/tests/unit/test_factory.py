"""Check unique factory discovery for the domain contracts."""

from importlib.metadata import distribution
from swarmauri_base._record_factory import record_factory


def test_default_factories():
    package = distribution("swarmauri_crypto_default")
    assert package.version == "0.1.0"
    expected = {
        "swarmauri.key_summaries": ["KeySummary"],
        "swarmauri.key_version_info": ["KeyVersionInfo"],
        "swarmauri.key_descriptors": ["KeyDescriptor"],
        "swarmauri.key_summary_pages": ["KeySummaryPage"],
        "swarmauri.crypto_key_refs": ["CryptoKeyRef"],
        "swarmauri.aead_ciphertexts": ["AEADCiphertext"],
        "swarmauri.wrapped_keys": ["WrappedKey"],
    }
    for group, names in expected.items():
        for name in names:
            (entry,) = package.entry_points.select(group=group, name=name)
            cls = entry.load()
            (base,) = cls.__bases__
            assert record_factory(base, group) is cls
