import pytest

from swarmauri_base.storage import StorageAdapterBase


@pytest.fixture
def adapter() -> StorageAdapterBase:
    class PathAdapter(StorageAdapterBase):
        def upload(self, key, data):
            pytest.fail("Unexpected upload")

        def download(self, key):
            pytest.fail("Unexpected download")

        @classmethod
        def from_uri(cls, uri):
            return cls()

    return PathAdapter()


@pytest.mark.parametrize(
    "key", ["../escape.txt", "safe/../escape.txt", r"safe\escape.txt"]
)
def test_normalize_key_rejects_traversal_keys(
    adapter: StorageAdapterBase, key: str
) -> None:
    with pytest.raises(ValueError, match="unsafe storage key"):
        adapter.normalize_key(key)


def test_download_target_for_key_resolves_inside_destination(
    adapter: StorageAdapterBase, tmp_path
) -> None:
    assert (
        adapter.download_target_for_key(tmp_path, "safe/file.txt")
        == tmp_path / "safe" / "file.txt"
    )


def test_download_target_for_key_rejects_escape(
    adapter: StorageAdapterBase, tmp_path
) -> None:
    with pytest.raises(ValueError, match="unsafe storage key"):
        adapter.download_target_for_key(tmp_path, "../escape.txt")


def test_storage_path_for_key_resolves_inside_root(
    adapter: StorageAdapterBase, tmp_path
) -> None:
    assert (
        adapter.storage_path_for_key(tmp_path, "safe/file.txt")
        == tmp_path / "safe" / "file.txt"
    )


@pytest.mark.unit
def test_prefix_transfer_and_optional_deletion(adapter, tmp_path, monkeypatch):
    import asyncio

    transfers = []
    monkeypatch.setattr(
        type(adapter),
        "download_prefix",
        lambda self, key, dest: transfers.append((key, dest)),
        raising=False,
    )
    adapter.download_dir("safe/", tmp_path)
    assert transfers == [("safe", tmp_path)]
    with pytest.raises(ValueError):
        adapter.download_dir("../escape", tmp_path)
    with pytest.raises(NotImplementedError):
        asyncio.run(adapter.remove_object("safe"))
    with pytest.raises(ValueError):
        asyncio.run(adapter.remove_object("../escape"))
