import pytest

from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


@pytest.mark.unit
@pytest.mark.parametrize(
    ("package", "adapter"),
    [
        ("minio", "MinioStorageAdapter"),
        ("s3", "S3StorageAdapter"),
        ("s3fs", "S3FSStorageAdapter"),
    ],
)
def test_community_storage_adapters(package, adapter):
    key = f"swarmauri.storage_adapters.{adapter}"
    assert key not in PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
    assert (
        PluginCitizenshipRegistry.SECOND_CLASS_REGISTRY[key]
        == f"swarmauri_storage_{package}.{adapter}"
    )


@pytest.mark.unit
def test_webdav_is_first_class():
    assert (
        PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            "swarmauri.storage_adapters.WebDAVStorageAdapter"
        ]
        == "swarmauri_storage_webdav.WebDAVStorageAdapter"
    )
