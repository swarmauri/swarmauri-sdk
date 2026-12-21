"""Shared package scheduling and native wheel isolation checks."""

from pathlib import Path

import pytest

pytest_plugins = ("pytest_sdk_ci",)


def test_native_partition_preserves_jobs_and_evidence():
    from scripts.package_ci import NATIVE, partition

    native = [
        {"package_path": p, "tests": str(i)} for i, p in enumerate(sorted(NATIVE))
    ]
    plain = {"package_path": "other", "tests": ""}
    assert partition([plain, native[0]]) == ([plain, native[0]], [])
    assert partition([*native, plain]) == ([plain], native)
    assert partition(native) == ([], native)


def test_private_native_wheels(tmp_path, native_wheel_path):
    from zipfile import ZipFile

    from scripts.native_wheels import pack, restore

    cache = tmp_path / "cache"
    wheel = native_wheel_path
    base = wheel.parent
    (cache / base).mkdir(parents=True)
    (cache / wheel).write_bytes(b"wheel")
    (cache / base / "other.whl").touch()
    (cache / base / "metadata.msgpack").touch()
    archive = tmp_path / "native.zip"
    digest = pack(cache, archive)
    with ZipFile(archive) as bundle:
        assert bundle.namelist() == [wheel.as_posix()]
    with pytest.raises(ValueError, match="digest"):
        restore(tmp_path / "bad", archive, "wrong")
    for name in ["first", "second"]:
        restore(tmp_path / name, archive, digest)
        assert (tmp_path / name / wheel).read_bytes() == b"wheel"
        (tmp_path / name / wheel).write_bytes(b"changed")


def test_bad_native_paths():
    from scripts.native_wheels import allowed

    assert not allowed(Path("sdists-v10/git/../x/gensim-4.whl"))
    assert not allowed(Path("sdists-v10/git/a/b/other-4.whl"))
