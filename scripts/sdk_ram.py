"""SDK-specific package eligibility. The runner owns resource checks."""

import sys
from shutil import disk_usage

# Allow room above sampled installed sizes (58 and 94 MiB). The controller
# independently checks cgroup headroom, mount safety and host memory.
MIN_FREE_MIB = {
    "30-standard-kernel/swarmauri_utils_image": 96,
    "50-community/swarmauri_vectorstore_fs": 160,
}


def eligible(member, free_bytes=None):
    if member in MIN_FREE_MIB:
        if free_bytes is None:
            try:
                free_bytes = disk_usage("/run/gsdeps").free
            except OSError:
                return False
        return free_bytes >= MIN_FREE_MIB[member] * 1024**2

    family = member.split("/")[-1].split("_")
    if len(family) < 3 or family[1] not in {
        "measurement",
        "metric",
        "similarity",
        "norm",
        "middleware",
    }:
        return False
    return "mutualinformation" not in member


if __name__ == "__main__":
    sys.exit(0 if eligible(sys.argv[1]) else 1)
