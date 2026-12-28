from __future__ import annotations

from abc import abstractmethod
import errno
import io
import mmap
import os
import re
import stat
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import BinaryIO, Literal

from pydantic import Field
from swarmauri_core.storage.IStorageAdapter import IStorageAdapter

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class StorageAdapterBase(IStorageAdapter, ComponentBase):
    """Abstract base class for storage adapters."""

    resource: str | None = Field(
        default=ResourceTypes.STORAGE_ADAPTER.value, frozen=True
    )
    type: Literal["StorageAdapterBase"] = "StorageAdapterBase"

    # ------------------------------------------------------------------
    def normalize_key(self, key: str, *, allow_empty: bool = False) -> str:
        """Return a normalized logical storage key."""
        normalized = str(key)
        if "\\" in normalized:
            raise ValueError(f"unsafe storage key: {key!r}")
        if normalized.startswith("/"):
            raise ValueError(f"unsafe storage key: {key!r}")
        if re.match(r"^[A-Za-z]:($|/)", normalized):
            raise ValueError(f"unsafe storage key: {key!r}")
        if not normalized:
            if allow_empty:
                return ""
            raise ValueError("storage key must not be empty")

        parts = normalized.split("/")
        if any(part in {"", ".", ".."} for part in parts):
            raise ValueError(f"unsafe storage key: {key!r}")
        return "/".join(parts)

    # ------------------------------------------------------------------
    def normalize_prefix(self, prefix: str) -> str:
        """Return a normalized logical storage prefix."""
        normalized = str(prefix).strip("/")
        return self.normalize_key(normalized, allow_empty=True)

    # ------------------------------------------------------------------
    def compose_key(self, *parts: str, allow_empty: bool = False) -> str:
        """Join logical storage key parts into a normalized key."""
        normalized_parts = []
        for part in parts:
            normalized_part = self.normalize_prefix(part)
            if normalized_part:
                normalized_parts.append(normalized_part)
        return self.normalize_key(
            "/".join(normalized_parts), allow_empty=allow_empty
        )

    # ------------------------------------------------------------------
    def storage_path_for_key(
        self,
        root: str | os.PathLike,
        key: str,
        *,
        allow_empty: bool = False,
    ) -> Path:
        """Resolve *key* beneath local storage *root*."""
        resolved_root = Path(root).expanduser().resolve()
        normalized_key = self.normalize_key(key, allow_empty=allow_empty)
        if not normalized_key:
            return resolved_root
        target = (resolved_root / Path(*normalized_key.split("/"))).resolve()
        if not target.is_relative_to(resolved_root):
            raise ValueError(f"storage key escapes root: {key!r}")
        return target

    # ------------------------------------------------------------------
    def download_target_for_key(
        self, dest_dir: str | os.PathLike, key: str
    ) -> Path:
        """Resolve a downloaded object key beneath *dest_dir*."""
        root = Path(dest_dir).expanduser().resolve()
        normalized_key = self.normalize_key(key)
        target = (root / Path(*normalized_key.split("/"))).resolve()
        if not target.is_relative_to(root):
            raise ValueError(f"object key escapes destination: {key!r}")
        return target

    # ------------------------------------------------------------------
    @abstractmethod
    def upload(self, key: str, data: BinaryIO) -> str:
        raise NotImplementedError("upload() must be implemented by subclass")

    # ------------------------------------------------------------------
    @abstractmethod
    def download(self, key: str) -> BinaryIO:
        raise NotImplementedError("download() must be implemented by subclass")

    # ------------------------------------------------------------------
    def upload_memoryview(self, key: str, payload: memoryview) -> str:
        return self.upload(key, io.BytesIO(payload))

    # ------------------------------------------------------------------
    def upload_mmap(self, key: str, payload: mmap.mmap) -> str:
        return self.upload_memoryview(key, memoryview(payload))

    # ------------------------------------------------------------------
    def get_blob(self, key: str) -> bytes:
        stream = self.download(key)
        try:
            return stream.read()
        finally:
            close = getattr(stream, "close", None)
            if callable(close):
                close()

    # ------------------------------------------------------------------
    def put_blob(self, key: str, data: bytes) -> str:
        buffer = io.BytesIO(data)
        return self.upload(key, buffer)

    # ------------------------------------------------------------------
    def download_memoryview(self, key: str) -> memoryview:
        return memoryview(self.get_blob(key))

    # ------------------------------------------------------------------
    @contextmanager
    def open_mmap(
        self, key: str, *, access: int = mmap.ACCESS_READ
    ) -> Iterator[mmap.mmap]:
        payload = self.get_blob(key)
        if not payload:
            raise ValueError("cannot create mmap for empty object")

        with tempfile.NamedTemporaryFile() as temp_file:
            temp_file.write(payload)
            temp_file.flush()
            with mmap.mmap(temp_file.fileno(), 0, access=access) as mapped:
                yield mapped

    # ------------------------------------------------------------------
    @staticmethod
    def _upload_directory_flags() -> int:
        """Return flags for secure descriptor-relative directory traversal."""
        if (
            os.open not in os.supports_dir_fd
            or os.scandir not in os.supports_fd
            or not hasattr(os, "O_DIRECTORY")
            or not hasattr(os, "O_NOFOLLOW")
            or not hasattr(os, "O_CLOEXEC")
        ):
            raise OSError(
                errno.ENOTSUP,
                "This platform lacks secure directory-relative file reads",
            )
        return os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC

    # ------------------------------------------------------------------
    @staticmethod
    def _open_upload_directory(path: Path, flags: int) -> int:
        """Open an absolute directory path without following any symlink."""
        descriptor = os.open(path.anchor, flags)
        try:
            for part in path.parts[1:]:
                child = os.open(part, flags, dir_fd=descriptor)
                os.close(descriptor)
                descriptor = child
            return descriptor
        except BaseException:
            os.close(descriptor)
            raise

    # ------------------------------------------------------------------
    @contextmanager
    def _open_upload_root(
        self, src: str | os.PathLike
    ) -> Iterator[tuple[Path, int]]:
        """Anchor *src* to a held directory descriptor without symlinks."""
        source = Path(src).expanduser()
        if ".." in source.parts:
            raise ValueError("upload source must not contain parent traversal")
        if not source.is_absolute():
            source = Path.cwd() / source

        metadata = source.lstat()
        if stat.S_ISLNK(metadata.st_mode):
            raise ValueError("upload source directory must not be a symlink")
        if not stat.S_ISDIR(metadata.st_mode):
            raise NotADirectoryError(source)

        resolved = source.resolve(strict=True)
        if resolved != source:
            raise ValueError("upload source path must not contain symlinks")

        flags = self._upload_directory_flags()
        descriptor = self._open_upload_directory(source, flags)
        try:
            if not os.path.samestat(metadata, os.fstat(descriptor)):
                raise PermissionError("upload source changed while opening")
            yield resolved, descriptor
        finally:
            os.close(descriptor)

    # ------------------------------------------------------------------
    @staticmethod
    def _validate_upload_entry(
        root: Path,
        relative: Path,
        metadata: os.stat_result,
    ) -> None:
        """Confirm an entry still resolves to the held source tree."""
        resolved = (root / relative).resolve(strict=True)
        if not resolved.is_relative_to(root):
            raise ValueError(
                f"upload source escapes root: {relative.as_posix()}"
            )
        if not os.path.samestat(metadata, resolved.stat()):
            raise PermissionError(
                "upload source changed during traversal: "
                f"{relative.as_posix()}"
            )

    # ------------------------------------------------------------------
    def _walk_upload_tree(
        self,
        root: Path,
        descriptor: int,
        relative_dir: Path,
        prefix: str,
        *,
        upload: bool,
    ) -> None:
        """Validate or upload a tree through held directory descriptors."""
        directory_flags = self._upload_directory_flags()
        file_flags = (
            os.O_RDONLY
            | os.O_NOFOLLOW
            | os.O_CLOEXEC
            | getattr(os, "O_BINARY", 0)
            | getattr(os, "O_NONBLOCK", 0)
        )

        with os.scandir(descriptor) as entries:
            for entry in entries:
                relative = relative_dir / entry.name
                metadata = entry.stat(follow_symlinks=False)

                if stat.S_ISLNK(metadata.st_mode):
                    raise ValueError(
                        "upload source contains a symlink: "
                        f"{relative.as_posix()}"
                    )
                if not (
                    stat.S_ISDIR(metadata.st_mode)
                    or stat.S_ISREG(metadata.st_mode)
                ):
                    raise ValueError(
                        "upload source contains a non-regular entry: "
                        f"{relative.as_posix()}"
                    )

                self._validate_upload_entry(root, relative, metadata)

                if stat.S_ISDIR(metadata.st_mode):
                    child = os.open(
                        entry.name,
                        directory_flags,
                        dir_fd=descriptor,
                    )
                    try:
                        if not os.path.samestat(metadata, os.fstat(child)):
                            raise PermissionError(
                                "upload directory changed during traversal: "
                                f"{relative.as_posix()}"
                            )
                        self._walk_upload_tree(
                            root,
                            child,
                            relative,
                            prefix,
                            upload=upload,
                        )
                    finally:
                        os.close(child)
                    continue

                if not upload:
                    continue

                source = os.open(
                    entry.name,
                    file_flags,
                    dir_fd=descriptor,
                )
                try:
                    opened_metadata = os.fstat(source)
                    if not stat.S_ISREG(opened_metadata.st_mode):
                        raise ValueError(
                            "upload source is not a regular file: "
                            f"{relative.as_posix()}"
                        )
                    if not os.path.samestat(metadata, opened_metadata):
                        raise PermissionError(
                            "upload source changed while opening: "
                            f"{relative.as_posix()}"
                        )

                    with os.fdopen(source, "rb") as handle:
                        source = -1
                        key = self.compose_key(prefix, relative.as_posix())
                        self.upload(key, handle)
                finally:
                    if source >= 0:
                        os.close(source)

    # ------------------------------------------------------------------
    def _prepare_upload_dir(self, prefix: str) -> None:
        """Prepare backend state after the source tree is validated."""
        del prefix

    # ------------------------------------------------------------------
    def upload_dir(self, src: str | os.PathLike, *, prefix: str = "") -> None:
        """Recursively upload regular files without following symlinks."""
        normalized_prefix = self.normalize_prefix(prefix)
        if os.name == "nt":
            from ._windows_upload import iter_files

            root = Path(src).expanduser().absolute()
            for relative, _ in iter_files(root):
                self.compose_key(normalized_prefix, relative.as_posix())
            self._prepare_upload_dir(normalized_prefix)
            for relative, stream in iter_files(root):
                key = self.compose_key(normalized_prefix, relative.as_posix())
                self.upload(key, stream)
            return
        with self._open_upload_root(src) as (root, descriptor):
            self._walk_upload_tree(
                root,
                descriptor,
                Path(),
                normalized_prefix,
                upload=False,
            )
        with self._open_upload_root(src) as (root, descriptor):
            self._prepare_upload_dir(normalized_prefix)
            self._walk_upload_tree(
                root,
                descriptor,
                Path(),
                normalized_prefix,
                upload=True,
            )

    # ------------------------------------------------------------------
    def push(self, src: str | os.PathLike, *, prefix: str = "") -> None:
        self.upload_dir(src, prefix=prefix)

    # ------------------------------------------------------------------
    def download_dir(self, prefix: str, dest_dir: str | os.PathLike) -> None:
        """Use the prefix transfer API exposed by Git storage filters."""
        download = getattr(self, "download_prefix", None)
        if not callable(download):
            raise NotImplementedError("Directory transfer unsupported")
        download(self.normalize_prefix(prefix), dest_dir)

    # ------------------------------------------------------------------
    def pull(self, prefix: str, dest_dir: str | os.PathLike) -> None:
        self.download_dir(prefix, dest_dir)

    # ------------------------------------------------------------------
    async def ensure_bucket(self) -> None:
        return

    # ------------------------------------------------------------------
    async def put_bytes(
        self, object_key: str, data: bytes, content_type: str
    ) -> None:
        del content_type
        self.put_blob(object_key, data)

    # ------------------------------------------------------------------
    async def get_bytes(self, object_key: str) -> bytes:
        return self.get_blob(object_key)

    # ------------------------------------------------------------------
    def _parse_range(
        self, start: int, length: int, total: int
    ) -> tuple[int, int]:
        if total < 0:
            raise ValueError("total must be >= 0")
        if start < 0:
            raise ValueError("start must be >= 0")
        if length <= 0:
            raise ValueError("length must be > 0")
        if start >= total:
            raise ValueError("range start out of bounds")

        end_exclusive = min(start + length, total)
        if end_exclusive <= start:
            raise ValueError("invalid range interval")
        return start, end_exclusive

    # ------------------------------------------------------------------
    def _parse_range_header(
        self, range_header: str, total_size: int
    ) -> tuple[int, int]:
        """Return inclusive ``(start, end)`` for a valid HTTP Range header."""
        if total_size <= 0:
            raise ValueError("total_size must be > 0")

        m = re.fullmatch(r"bytes=(\d*)-(\d*)", range_header.strip())
        if not m:
            raise ValueError("invalid range header")

        start_s, end_s = m.group(1), m.group(2)

        if start_s == "" and end_s == "":
            raise ValueError("invalid range header")

        if start_s == "":
            suffix_len = int(end_s)
            if suffix_len <= 0:
                raise ValueError("invalid suffix length")
            start = max(total_size - suffix_len, 0)
            end = total_size - 1
            return start, end

        start = int(start_s)
        if start >= total_size:
            raise ValueError("range start out of bounds")

        if end_s == "":
            end = total_size - 1
        else:
            end = min(int(end_s), total_size - 1)

        if end < start:
            raise ValueError("invalid range interval")

        return start, end

    # ------------------------------------------------------------------
    async def get_range(
        self, object_key: str, start: int, length: int
    ) -> bytes:
        payload = await self.get_bytes(object_key)
        parsed_start, parsed_end = self._parse_range(
            start, length, len(payload)
        )
        return payload[parsed_start:parsed_end]

    # ------------------------------------------------------------------
    async def remove_object(self, object_key: str) -> None:
        """Reject unsafe keys even on providers without deletion support."""
        self.normalize_key(object_key)
        raise NotImplementedError(
            f"{type(self).__name__} does not support object deletion"
        )

    # ------------------------------------------------------------------
    @classmethod
    @abstractmethod
    def from_uri(cls, uri: str) -> StorageAdapterBase:
        raise NotImplementedError("from_uri() must be implemented by subclass")
