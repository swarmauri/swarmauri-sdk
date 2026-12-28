"""Compatibility imports. New code should import the strategy packages."""

from swarmauri_authoritystrategy_delegated import DelegatedAuthorityStrategy
from swarmauri_authoritystrategy_workload import WorkloadAuthorityStrategy

__all__ = ["DelegatedAuthorityStrategy", "WorkloadAuthorityStrategy"]
