import io
import os

import pytest

from swarmauri_base.storage import StorageAdapterBase

pytestmark = pytest.mark.unit


class DummyStorageAdapter(StorageAdapterBase):
    def __init__(self):
        super().__init__()
        self._store: dict[str, bytes] = {}
        self.upload_dir_calls: list[tuple[str, str]] = []
        self.download_dir_calls: list[tuple[str, str]] = []

    def upload(self, key: str, data: io.BytesIO) -> str:
        self._store[key] = data.read()
        return f"dummy://{key}"

    def download(self, key: str) -> io.BytesIO:
        return io.BytesIO(self._store[key])

    def upload_dir(self, src: str, *, prefix: str = "") -> None:
        self.upload_dir_calls.append((src, prefix))

    def download_dir(self, prefix: str, dest_dir: str) -> None:
        self.download_dir_calls.append((prefix, dest_dir))

    @classmethod
    def from_uri(cls, uri: str) -> "DummyStorageAdapter":
        return cls()


class UploadingStorageAdapter(DummyStorageAdapter):
    upload_dir = StorageAdapterBase.upload_dir


def test_storage_adapter_base_blob_helpers():
    adapter = DummyStorageAdapter()
    uri = adapter.put_blob("demo.txt", b"payload")
    assert uri == "dummy://demo.txt"
    assert adapter.get_blob("demo.txt") == b"payload"


def test_storage_adapter_base_push_pull():
    adapter = DummyStorageAdapter()
    adapter.push("src", prefix="prefix")
    adapter.pull("prefix", "dest")
    assert adapter.upload_dir_calls == [("src", "prefix")]
    assert adapter.download_dir_calls == [("prefix", "dest")]


def test_storage_adapter_base_parse_range():
    adapter = DummyStorageAdapter()
    assert adapter._parse_range(start=0, length=5, total=10) == (0, 5)
    assert adapter._parse_range(start=8, length=10, total=10) == (8, 10)


def test_storage_adapter_base_parse_range_header():
    adapter = DummyStorageAdapter()
    assert adapter._parse_range_header("bytes=0-4", 10) == (0, 4)
    assert adapter._parse_range_header("bytes=3-", 10) == (3, 9)
    assert adapter._parse_range_header("bytes=-4", 10) == (6, 9)


def _symlink(link, target, *, target_is_directory):
    try:
        link.symlink_to(target, target_is_directory=target_is_directory)
    except OSError as exc:
        if getattr(exc, "winerror", None) == 1314:
            pytest.skip("Windows symlink privilege unavailable")
        raise


def test_upload_dir_preserves_regular_file_keys_and_contents(tmp_path):
    source = tmp_path / "source"
    nested = source / "nested"
    nested.mkdir(parents=True)
    (source / "root.txt").write_bytes(b"root")
    (nested / "child.txt").write_bytes(b"child")
    adapter = UploadingStorageAdapter()

    adapter.push(source, prefix="prefix")

    assert adapter._store == {
        "prefix/root.txt": b"root",
        "prefix/nested/child.txt": b"child",
    }


@pytest.mark.parametrize("target_is_directory", [False, True])
def test_upload_dir_rejects_symlinks_before_upload(
    tmp_path, target_is_directory
):
    source = tmp_path / "source"
    source.mkdir()
    (source / "regular.txt").write_bytes(b"regular")
    outside = tmp_path / "outside"
    if target_is_directory:
        outside.mkdir()
    else:
        outside.write_bytes(b"secret")
    _symlink(
        source / "link",
        outside,
        target_is_directory=target_is_directory,
    )
    adapter = UploadingStorageAdapter()

    with pytest.raises(ValueError, match="symlink"):
        adapter.upload_dir(source)

    assert adapter._store == {}


def test_upload_dir_rejects_symlink_root(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    (source / "secret.txt").write_bytes(b"secret")
    link = tmp_path / "link"
    _symlink(link, source, target_is_directory=True)
    adapter = UploadingStorageAdapter()

    with pytest.raises(ValueError, match="symlink"):
        adapter.upload_dir(link)

    assert adapter._store == {}


@pytest.mark.skipif(not hasattr(os, "mkfifo"), reason="requires POSIX FIFO")
def test_upload_dir_rejects_non_regular_entries(tmp_path):
    source = tmp_path / "source"
    source.mkdir()
    os.mkfifo(source / "pipe")
    adapter = UploadingStorageAdapter()

    with pytest.raises(ValueError, match="non-regular"):
        adapter.upload_dir(source)

    assert adapter._store == {}


@pytest.mark.skipif(
    not hasattr(os, "O_NOFOLLOW"), reason="requires no-follow file opens"
)
def test_upload_dir_rejects_file_swapped_for_symlink(tmp_path, monkeypatch):
    source = tmp_path / "source"
    source.mkdir()
    payload = source / "payload.txt"
    payload.write_bytes(b"public")
    outside = tmp_path / "secret.txt"
    outside.write_bytes(b"secret")
    moved = source / "moved.txt"
    original_open = os.open
    swapped = False

    def swap_before_file_open(path, flags, mode=0o777, *, dir_fd=None):
        nonlocal swapped
        if (
            path == "payload.txt"
            and dir_fd is not None
            and not flags & os.O_DIRECTORY
            and not swapped
        ):
            swapped = True
            payload.rename(moved)
            payload.symlink_to(outside)
        return original_open(path, flags, mode, dir_fd=dir_fd)

    monkeypatch.setattr(os, "open", swap_before_file_open)
    adapter = UploadingStorageAdapter()

    with pytest.raises(OSError):
        adapter.upload_dir(source)

    assert adapter._store == {}


def test_upload_dir_fails_closed_without_secure_primitives(
    tmp_path, monkeypatch
):
    source = tmp_path / "source"
    source.mkdir()
    monkeypatch.setattr(os, "supports_dir_fd", set())
    adapter = UploadingStorageAdapter()

    with pytest.raises(OSError, match="secure directory-relative"):
        adapter._upload_directory_flags()

    assert adapter._store == {}


@pytest.mark.skipif(os.name != "nt", reason="Windows directory junctions")
def test_upload_dir_rejects_windows_junction(tmp_path):
    import _winapi

    source = tmp_path / "tree"
    outside = tmp_path / "outside"
    source.mkdir()
    outside.mkdir()
    (source / "normal").write_bytes(b"normal")
    (outside / "private").write_bytes(b"private")
    _winapi.CreateJunction(str(outside), str(source / "link"))
    adapter = UploadingStorageAdapter()
    with pytest.raises(ValueError, match="reparse"):
        adapter.upload_dir(source)
    assert adapter._store == {}


@pytest.mark.skipif(os.name == "nt", reason="non-Windows discovery")
def test_windows_upload_imports_without_windows_bindings(tmp_path):
    from swarmauri_base.storage._windows_upload import iter_files

    with pytest.raises(OSError, match="requires Windows"):
        next(iter_files(tmp_path))
