from importlib.metadata import distribution

import pytest
from swarmauri_base.storage import StorageAdapterBase
from swarmauri_storage_github_release import GithubReleaseStorageAdapter


@pytest.mark.unit
@pytest.mark.parametrize(
    ("group", "name"),
    [
        ("swarmauri.storage_adapters", "GithubReleaseStorageAdapter"),
        ("peagen.plugins.storage_adapters", "gh_release"),
    ],
)
def test_release_storage_entry_points(group, name):
    entries = distribution("swarmauri_storage_github_release").entry_points
    (entry,) = entries.select(group=group, name=name)
    assert entry.load() is GithubReleaseStorageAdapter
    assert issubclass(GithubReleaseStorageAdapter, StorageAdapterBase)
