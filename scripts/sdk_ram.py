"""Select a private bounded dependency cache only for small SDK jobs."""

import os
import shutil
import sys
import tempfile
from pathlib import Path

MIB = 1024**2
TARGET = Path("/run/gsdeps")


def eligible(member, mounts, available, limit, used, free):
    family = member.split("/")[-1].split("_")
    if len(family) < 3 or family[1] not in {
        "measurement",
        "metric",
        "similarity",
        "norm",
        "middleware",
    }:
        return False
    if (
        "mutualinformation" in member
        or available < 10 * 1024 * MIB
        or limit - used < 2048 * MIB
        or free < 480 * MIB
    ):
        return False
    for line in mounts.splitlines():
        _, path, kind, options, *_ = line.split()
        if path == TARGET.as_posix():
            return kind == "tmpfs" and {
                "rw",
                "nodev",
                "nosuid",
                "noswap",
                "size=524288k",
            } <= set(options.split(","))
    return False


def select(member):
    try:
        if (
            not TARGET.is_mount()
            or TARGET.is_symlink()
            or TARGET.stat().st_uid != os.getuid()
        ):
            return ""
        root = Path("/sys/fs/cgroup")
        available = (
            int(Path("/proc/meminfo").read_text().split("MemAvailable:")[1].split()[0])
            * 1024
        )
        if eligible(
            member,
            Path("/proc/self/mounts").read_text(),
            available,
            int((root / "memory.max").read_text()),
            int((root / "memory.current").read_text()),
            shutil.disk_usage(TARGET).free,
        ):
            return tempfile.mkdtemp(dir=TARGET, prefix="uv-")
    except (OSError, ValueError, IndexError):
        pass
    return ""


if __name__ == "__main__":
    print(select(sys.argv[1]))
