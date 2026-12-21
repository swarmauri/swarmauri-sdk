"""Transport only pinned uv's compiled wheel files between jobs of one run."""

import hashlib
import os
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile


def allowed(path):
    parts = path.parts
    return (
        len(parts) == 5
        and not path.is_absolute()
        and ".." not in parts
        and parts[0] == "sdists-v10"
        and parts[1] == "git"
        and path.name.startswith("gensim-")
        and path.suffix == ".whl"
    )


def pack(cache, target):
    with ZipFile(target, "x") as bundle:
        for wheel in cache.glob("sdists-v10/git/*/*/gensim-*.whl"):
            rel = wheel.relative_to(cache)
            if allowed(rel) and wheel.resolve() == cache.resolve() / rel:
                print("Exporting", wheel.name)
                bundle.write(wheel, rel.as_posix())
    return hashlib.sha256(target.read_bytes()).hexdigest()


def restore(cache, target, expected):
    if hashlib.sha256(target.read_bytes()).hexdigest() != expected:
        raise ValueError("Unexpected native bundle digest")
    with ZipFile(target) as bundle:
        for name in bundle.namelist():
            dest = cache / name
            if not allowed(Path(name)) or dest.resolve() != cache.resolve() / name:
                raise ValueError("Unexpected native cache path")
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as output:
                output.write(bundle.read(name))
            print("Restored", dest.name)


if __name__ == "__main__":
    root = Path(subprocess.check_output(["uv", "cache", "dir"], text=True).strip())
    archive = Path(sys.argv[2])
    if sys.argv[1] == "pack":
        digest = pack(root, archive)
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            print(f"digest={digest}", file=output)
    elif sys.argv[1] == "restore":
        restore(root, archive, os.environ["WHEEL_DIGEST"])
    else:
        raise SystemExit("Expected pack or restore")
