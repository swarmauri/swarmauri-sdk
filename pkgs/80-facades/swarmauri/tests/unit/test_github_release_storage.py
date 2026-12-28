import pytest

from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
def test_github_release_is_community_storage():
    registry = PluginCitizenshipRegistry
    key = "swarmauri.storage_adapters.GithubReleaseStorageAdapter"
    assert registry.SECOND_CLASS_REGISTRY[key] == (
        "swarmauri_storage_github_release.GithubReleaseStorageAdapter"
    )
    assert key not in registry.FIRST_CLASS_REGISTRY
    for entries in (
        registry.FIRST_CLASS_REGISTRY,
        registry.SECOND_CLASS_REGISTRY,
    ):
        assert "swarmauri.storage_adapters.GithubStorageAdapter" not in entries
