"""Existing core imports preserve type identity across the specs split."""

from importlib import import_module

import pytest


@pytest.mark.unit
@pytest.mark.parametrize(
    ("old_domain", "old_name", "domain", "name"),
    [
        ("certs.ICertService", "SubjectSpec", "certs", "SubjectSpec"),
        ("certs.ICertService", "AltNameSpec", "certs", "AltNameSpec"),
        (
            "certs.ICertService",
            "BasicConstraintsSpec",
            "certs",
            "BasicConstraintsSpec",
        ),
        ("certs.ICertService", "KeyUsageSpec", "certs", "KeyUsageSpec"),
        (
            "certs.ICertService",
            "ExtendedKeyUsageSpec",
            "certs",
            "ExtendedKeyUsageSpec",
        ),
        (
            "certs.ICertService",
            "NameConstraintsSpec",
            "certs",
            "NameConstraintsSpec",
        ),
        (
            "certs.ICertService",
            "CertExtensionSpec",
            "certs",
            "CertExtensionSpec",
        ),
        ("cipher_suites.types", "KeyRef", "cipher_suites", "KeyRef"),
        ("cipher_suites.types", "OpSupports", "cipher_suites", "OpSupports"),
        ("cipher_suites.types", "Features", "cipher_suites", "Features"),
        (
            "cipher_suites.types",
            "NormalizedDescriptor",
            "cipher_suites",
            "NormalizedDescriptor",
        ),
        ("middlewares.IMiddleware", "Message", "middlewares", "ASGIMessage"),
        (
            "video_lipsync.types",
            "LipSyncJobEvent",
            "video_lipsync",
            "LipSyncJobEvent",
        ),
    ],
)
def test_same_type(old_domain, old_name, domain, name):
    before = import_module(f"swarmauri_core.{old_domain}")
    after = import_module(f"swarmauri_specs.{domain}")
    assert getattr(before, old_name) is getattr(after, name)
