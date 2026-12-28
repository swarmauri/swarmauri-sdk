"""Windows source traversal for directory uploads."""

from __future__ import annotations

import ctypes
import os
import stat
from collections.abc import Iterator
from contextlib import ExitStack, contextmanager
from pathlib import Path
from typing import BinaryIO

if os.name == "nt":
    import msvcrt
    from ctypes import wintypes

    _kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    _create = _kernel.CreateFileW
    _create.argtypes = [
        wintypes.LPCWSTR,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.LPVOID,
        wintypes.DWORD,
        wintypes.DWORD,
        wintypes.HANDLE,
    ]
    _create.restype = wintypes.HANDLE
    _info = _kernel.GetFileInformationByHandleEx
    _info.argtypes = [
        wintypes.HANDLE,
        ctypes.c_int,
        wintypes.LPVOID,
        wintypes.DWORD,
    ]
    _info.restype = wintypes.BOOL
    _close = _kernel.CloseHandle
    _close.argtypes = [wintypes.HANDLE]
    _close.restype = wintypes.BOOL

_OPEN_EXISTING = 3
_SHARE_READ = 1
_READ_ATTRIBUTES = 0x80
_GENERIC_READ = 0x80000000
_OPEN_REPARSE_POINT = 0x00200000
_BACKUP_SEMANTICS = 0x02000000
_FILE_ATTRIBUTE_TAG_INFO = 9


@contextmanager
def _hold(path: Path, *, directory: bool) -> Iterator[BinaryIO | None]:
    """Pin an entry against rename and reject reparse points on the handle."""
    handle = _create(
        str(path),
        _READ_ATTRIBUTES if directory else _GENERIC_READ,
        _SHARE_READ,
        None,
        _OPEN_EXISTING,
        _OPEN_REPARSE_POINT | _BACKUP_SEMANTICS,
        None,
    )
    if handle == wintypes.HANDLE(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        info = (wintypes.DWORD * 2)()
        if not _info(
            handle, _FILE_ATTRIBUTE_TAG_INFO, info, ctypes.sizeof(info)
        ):
            raise ctypes.WinError(ctypes.get_last_error())
        if info[0] & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(
                "upload source contains a symlink or reparse point"
            )
        if bool(info[0] & stat.FILE_ATTRIBUTE_DIRECTORY) != directory:
            raise PermissionError("upload entry changed type during traversal")
        if directory:
            yield None
            return
        descriptor = msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)
        handle = None  # Ownership transferred to the descriptor.
        with os.fdopen(descriptor, "rb") as stream:
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                raise ValueError("upload source contains a non-regular entry")
            yield stream
    finally:
        if handle is not None:
            _close(handle)


def _walk(root: Path, parent: Path) -> Iterator[tuple[Path, BinaryIO]]:
    with os.scandir(parent) as entries:
        for entry in entries:
            path = parent / entry.name
            metadata = path.lstat()
            if metadata.st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                raise ValueError(
                    "upload source contains a symlink or reparse point"
                )
            directory = stat.S_ISDIR(metadata.st_mode)
            with _hold(path, directory=directory) as stream:
                if directory:
                    yield from _walk(root, path)
                elif stream is not None:
                    if not os.path.samestat(
                        metadata, os.fstat(stream.fileno())
                    ):
                        raise PermissionError(
                            "upload source changed while opening"
                        )
                    yield path.relative_to(root), stream


def iter_files(root: Path) -> Iterator[tuple[Path, BinaryIO]]:
    """Hold each parent open until the last descendant is consumed."""
    if os.name != "nt":
        raise OSError("Windows upload traversal requires Windows")
    if ".." in root.parts or not root.is_absolute() or len(root.drive) != 2:
        raise ValueError("a local source without parent traversal is required")
    with ExitStack() as stack:
        for directory in (*reversed(root.parents), root):
            stack.enter_context(_hold(directory, directory=True))
        yield from _walk(root, root)
