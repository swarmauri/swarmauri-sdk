"""Swarmauri policy for the license-gate pytest plugin."""

import pytest
from license_gate import (
    accept_dependencies,
    DependencyPath,
    PackageLicense,
    _collect_dependency_paths,
    _collect_licenses,
)

pytest_plugins = ("license_gate",)

__all__ = [
    "DependencyPath",
    "PackageLicense",
    "_collect_dependency_paths",
    "_collect_licenses",
]

# Dependencies approved by Swarmauri policy despite imperfect or compound
# package metadata that does not normalize cleanly to STANDARD_LICENSES.
_KNOWN_ACCEPTED_DEPS = {
    "cachetools",
    "google-auth",
    "isodate",
    "jmespath",
    "numpy",
    "pyasn1",
    "pyasn1-modules",
    "pycparser",
    "pyrfc3339",
    "rsa",
    "s3transfer",
    "starlette",
    "tenacity",
    "transformers",
    "wrapt",
}


@pytest.hookimpl(trylast=True)
def pytest_configure(config: pytest.Config) -> None:
    accept_dependencies(config, _KNOWN_ACCEPTED_DEPS)
