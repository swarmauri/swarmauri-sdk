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


@pytest.mark.parametrize("size", [0, 1, 32, 33, 142, 280, 1015])
def test_bounded_native_priority(size):
    from scripts.package_ci import NATIVE, dispatch_groups

    entries = [{"package_path": p, "tests": "evidence"} for p in sorted(NATIVE)] + [
        {"package_path": str(i), "tests": ""} for i in range(size)
    ]
    first, second = dispatch_groups(entries)
    assert len(second) <= 256
    assert len(first) == min(size, max(32, len(entries) - 256))
    assert second[0]["native"]
    assert {j["package_path"] for j in second if j.get("native")} == NATIVE
    assert sorted((j["package_path"], j["tests"]) for j in first + second) == sorted(
        (j["package_path"], j["tests"]) for j in entries
    )


def test_ram_guards():
    from scripts.sdk_ram import MIB, eligible

    mount = "tmpfs /run/gsdeps tmpfs rw,nosuid,nodev,noswap,size=524288k 0 0"
    member = "40-standards/swarmauri_metric_small"
    args = [member, mount, 12000 * MIB, 6144 * MIB, 300 * MIB, 512 * MIB]
    assert eligible(*args)
    for i, val in [
        (0, "50-community/swarmauri_embedding_mlm"),
        (1, mount.replace("noswap", "swap")),
        (2, 500 * MIB),
        (4, 5500 * MIB),
        (5, 20 * MIB),
    ]:
        changed = args.copy()
        changed[i] = val
        assert not eligible(*changed)
